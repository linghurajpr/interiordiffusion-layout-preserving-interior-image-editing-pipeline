from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from PIL import Image
import torch
from diffusers import StableDiffusionImg2ImgPipeline
import io
import os
from datetime import datetime
import uvicorn

app = FastAPI(title="InteriorDiffusion API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OUTPUTS_DIR = "outputs"
os.makedirs(OUTPUTS_DIR, exist_ok=True)

pipe = None
device = "cuda" if torch.cuda.is_available() else "cpu"

def load_model():
    global pipe
    if pipe is None:
        print("Loading Stable Diffusion model...")
        print(f"Using device: {device}")

        pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16 if device == "cuda" else torch.float32,
            safety_checker=None,
            requires_safety_checker=False
        )
        pipe = pipe.to(device)

        if device == "cuda":
            pipe.enable_attention_slicing()

        print("Model loaded successfully!")
    return pipe

@app.on_event("startup")
async def startup_event():
    load_model()

@app.get("/")
async def root():
    return {
        "message": "InteriorDiffusion API",
        "status": "running",
        "device": device,
        "endpoints": {
            "generate": "/generate (POST)"
        }
    }

@app.post("/generate")
async def generate_image(
    image: UploadFile = File(...),
    prompt: str = Form(...)
):
    try:
        image_data = await image.read()
        input_image = Image.open(io.BytesIO(image_data)).convert("RGB")

        input_image = input_image.resize((512, 512))

        system_prompt = (
            f"{prompt}, interior design, professional photography, "
            "high quality, detailed textures, realistic lighting, "
            "coherent furniture placement, preserved room layout"
        )

        negative_prompt = (
            "blurry, distorted, low quality, unrealistic layout, "
            "deformed furniture, bad anatomy, watermark, text, "
            "oversaturated, cartoon, painting"
        )

        print(f"Generating image with prompt: {system_prompt}")
        print(f"Negative prompt: {negative_prompt}")

        model = load_model()

        result = model(
            prompt=system_prompt,
            image=input_image,
            strength=0.6,
            guidance_scale=7.5,
            negative_prompt=negative_prompt,
            num_inference_steps=30
        )

        output_image = result.images[0]

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"interior_{timestamp}.png"
        output_path = os.path.join(OUTPUTS_DIR, output_filename)

        output_image.save(output_path)

        print(f"Image generated successfully: {output_path}")

        return FileResponse(
            output_path,
            media_type="image/png",
            filename=output_filename
        )

    except Exception as e:
        print(f"Error generating image: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "device": device,
        "model_loaded": pipe is not None
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
