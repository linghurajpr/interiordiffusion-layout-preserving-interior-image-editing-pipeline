# InteriorDiffusion - Layout Preserving Interior Image Editing Pipeline

Transform your interior spaces with AI-powered design generation using Stable Diffusion.

## Features

- Upload interior room images
- Describe desired redesign with natural language prompts
- AI-powered image generation preserving room layout
- Before/After comparison view
- Download generated designs
- Clean, modern UI

## Architecture

### Frontend
- **Framework**: Next.js 13 with React
- **Styling**: Tailwind CSS
- **UI Components**: shadcn/ui
- **Port**: http://localhost:3000

### Backend
- **Framework**: FastAPI (Python)
- **AI Model**: Stable Diffusion v1.5 (runwayml/stable-diffusion-v1-5)
- **Pipeline**: StableDiffusionImg2ImgPipeline
- **Port**: http://localhost:8000

## Prerequisites

### Frontend
- Node.js 18+ and npm

### Backend
- Python 3.9+
- pip
- (Optional) CUDA-capable GPU for faster generation

## Installation

### 1. Frontend Setup

```bash
# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend will be available at http://localhost:3000

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI server
python main.py
```

The backend API will be available at http://localhost:8000

**Note**: The first time you run the backend, it will download the Stable Diffusion model (~4GB). This may take several minutes depending on your internet connection.

## Usage

1. **Start both servers**:
   - Terminal 1: Run the frontend (`npm run dev` in project root)
   - Terminal 2: Run the backend (`python main.py` in backend folder)

2. **Open the application**:
   - Navigate to http://localhost:3000 in your browser

3. **Generate designs**:
   - Click to upload an interior room image
   - Enter a design prompt (e.g., "modern minimalist living room with white furniture")
   - Click "Generate Design"
   - Wait for the AI to process (typically 10-30 seconds)
   - View the generated result and download if desired

## Generation Parameters

The AI model uses the following parameters for optimal results:

- **Strength**: 0.6 (controls how much the image changes)
- **Guidance Scale**: 7.5 (controls adherence to the prompt)
- **Image Size**: 512x512 (automatically resized)
- **Inference Steps**: 30

## System Prompting

The application enhances your prompt with additional instructions to:
- Preserve the room layout
- Improve interior design aesthetics
- Maintain realistic lighting and textures
- Keep furniture placement coherent

## Negative Prompting

Automatically applied negative prompts prevent:
- Blurry or distorted outputs
- Low quality results
- Unrealistic layouts
- Deformed furniture

## API Endpoints

### POST /generate
Generate a redesigned interior image.

**Request**:
- `image`: Image file (multipart/form-data)
- `prompt`: Text description of desired design

**Response**:
- Generated image file (PNG)

### GET /
API information and status

### GET /health
Health check endpoint

## Performance Notes

- **GPU (CUDA)**: Typically 10-20 seconds per generation
- **CPU Only**: May take 1-3 minutes per generation
- The model uses ~4-6GB of VRAM (GPU) or ~8GB RAM (CPU)

## Troubleshooting

### Backend won't start
- Ensure Python 3.9+ is installed
- Check that all dependencies are installed correctly
- Verify port 8000 is not in use

### Frontend can't connect to backend
- Verify the backend is running on port 8000
- Check CORS settings in backend/main.py
- Ensure both servers are running simultaneously

### Out of memory errors
- The model requires significant RAM/VRAM
- Try closing other applications
- Consider using a smaller batch size or lower resolution

### Slow generation times
- CPU-only inference is significantly slower than GPU
- First generation may be slower due to model initialization
- Subsequent generations should be faster

## Project Structure

```
InteriorDiffusion/
├── frontend (Next.js)
│   ├── app/
│   │   ├── page.tsx          # Main application UI
│   │   ├── layout.tsx
│   │   └── globals.css
│   ├── components/
│   │   └── ui/               # shadcn/ui components
│   ├── package.json
│   └── ...
│
├── backend (FastAPI)
│   ├── main.py               # FastAPI server & AI pipeline
│   ├── requirements.txt      # Python dependencies
│   ├── .gitignore
│   └── outputs/              # Generated images
│
└── README.md
```

## Technologies Used

- **Frontend**: React, Next.js 13, TypeScript, Tailwind CSS, shadcn/ui
- **Backend**: FastAPI, PyTorch, Diffusers, Transformers, Pillow
- **AI Model**: Stable Diffusion v1.5

## License

This project uses the Stable Diffusion v1.5 model which has its own license terms. Please review the model card and license before commercial use.

## Credits

- Stable Diffusion by Runway ML and Stability AI
- UI components by shadcn/ui
- Built with Next.js, FastAPI, and PyTorch
