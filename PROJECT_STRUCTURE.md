# InteriorDiffusion - Project Structure

## Overview

```
InteriorDiffusion/
├── frontend/              (Next.js Application)
│   ├── app/
│   │   ├── page.tsx      # Main application interface
│   │   ├── layout.tsx    # Root layout with metadata
│   │   └── globals.css   # Global styles
│   │
│   ├── components/
│   │   └── ui/           # shadcn/ui components
│   │       ├── button.tsx
│   │       ├── card.tsx
│   │       ├── textarea.tsx
│   │       └── ...       # Other UI components
│   │
│   ├── hooks/
│   │   └── use-toast.ts  # Toast notification hook
│   │
│   ├── lib/
│   │   └── utils.ts      # Utility functions
│   │
│   └── package.json      # Frontend dependencies
│
├── backend/              (FastAPI Application)
│   ├── main.py          # FastAPI server & AI pipeline
│   ├── requirements.txt # Python dependencies
│   ├── start.sh        # Unix startup script
│   ├── start.bat       # Windows startup script
│   ├── test_api.py     # API testing script
│   ├── .gitignore      # Git ignore rules
│   └── outputs/        # Generated images storage
│
├── README.md           # Comprehensive documentation
├── QUICKSTART.md       # Quick setup guide
├── EXAMPLE_PROMPTS.md  # Prompt examples and tips
└── PROJECT_STRUCTURE.md # This file
```

## Frontend Architecture

### Main Components

#### app/page.tsx
The main application interface containing:
- Image upload functionality
- Prompt input handling
- Generation request management
- Before/After image display
- Download functionality
- Loading and error states

**Key Features:**
- Client-side rendering (`'use client'` directive)
- React hooks for state management
- FormData for image upload
- Blob handling for image display

**State Management:**
```typescript
- originalImage: Base64 image preview
- generatedImage: Generated image blob URL
- prompt: User's design description
- isGenerating: Loading state
- error: Error message state
- selectedFile: File object for upload
```

### UI Components

Located in `components/ui/`, these are from shadcn/ui:
- **Button**: Action buttons with variants
- **Card**: Container components
- **Textarea**: Multi-line text input
- **Icons**: From lucide-react (Upload, Wand2, Download, etc.)

### Styling

- **Tailwind CSS**: Utility-first CSS framework
- **Custom Theme**: Defined in `tailwind.config.ts`
- **Responsive Design**: Grid layouts with breakpoints
- **Color Scheme**: Slate grays for neutral, professional look

## Backend Architecture

### main.py Structure

#### FastAPI Application
```python
app = FastAPI(title="InteriorDiffusion API")
```

#### CORS Configuration
Allows requests from frontend (localhost:3000):
```python
CORSMiddleware with:
- allow_origins: ["http://localhost:3000"]
- allow_credentials: True
- allow_methods: ["*"]
- allow_headers: ["*"]
```

#### Model Loading
- **Model**: runwayml/stable-diffusion-v1-5
- **Pipeline**: StableDiffusionImg2ImgPipeline
- **Device Detection**: Auto-selects CUDA or CPU
- **Optimization**: Attention slicing on GPU

#### API Endpoints

1. **GET /**
   - Returns API info and status
   - Shows available endpoints

2. **POST /generate**
   - Accepts image file and prompt
   - Processes image through AI pipeline
   - Returns generated image

3. **GET /health**
   - Health check endpoint
   - Shows model loaded status

### Image Processing Pipeline

1. **Input Processing**
   ```python
   - Read uploaded file
   - Convert to PIL Image
   - Resize to 512x512
   ```

2. **Prompt Enhancement**
   ```python
   System prompt adds:
   - "interior design"
   - "professional photography"
   - "high quality, detailed textures"
   - "realistic lighting"
   - "coherent furniture placement"
   - "preserved room layout"
   ```

3. **Negative Prompting**
   ```python
   Prevents:
   - Blurry, distorted results
   - Low quality outputs
   - Unrealistic layouts
   - Deformed furniture
   ```

4. **Generation**
   ```python
   Parameters:
   - strength: 0.6 (60% transformation)
   - guidance_scale: 7.5 (moderate adherence)
   - num_inference_steps: 30
   ```

5. **Output Processing**
   ```python
   - Save to outputs/ folder
   - Return as FileResponse
   - Timestamped filename
   ```

## Data Flow

### Frontend → Backend
```
1. User uploads image → Stored in React state
2. User enters prompt → Stored in React state
3. Click Generate → Create FormData
4. POST to /generate → Send image + prompt
5. Wait for response → Show loading state
6. Receive image blob → Create object URL
7. Display result → Show in UI
```

### Backend Processing
```
1. Receive request → Extract file and prompt
2. Load image → Convert to PIL Image
3. Resize → 512x512 pixels
4. Enhance prompt → Add system instructions
5. Load model → If not already loaded
6. Generate → Run through Stable Diffusion
7. Save output → To outputs/ folder
8. Return → Send image file back
```

## Configuration Files

### package.json
- Next.js dependencies
- UI component libraries
- Build and dev scripts

### requirements.txt
- FastAPI framework
- PyTorch (deep learning)
- Diffusers (Stable Diffusion)
- Pillow (image processing)
- Transformers (model support)

### tailwind.config.ts
- Custom color schemes
- Component styling
- Responsive breakpoints

### tsconfig.json
- TypeScript configuration
- Path aliases (@/)
- Compiler options

## File Storage

### Frontend (Browser)
- Original images: Base64 in memory
- Generated images: Blob URLs in memory
- No persistent storage

### Backend (Server)
- Generated images: Saved to `outputs/` folder
- File naming: `interior_YYYYMMDD_HHMMSS.png`
- Model cache: `~/.cache/huggingface/`

## Dependencies

### Frontend Core
- next: 13.5.1
- react: 18.2.0
- react-dom: 18.2.0
- typescript: 5.2.2

### Frontend UI
- tailwindcss: 3.3.3
- lucide-react: 0.446.0
- @radix-ui/*: Various UI primitives

### Backend Core
- fastapi: 0.109.0
- uvicorn: 0.27.0
- torch: 2.1.2

### Backend AI
- diffusers: 0.25.1
- transformers: 4.36.2
- accelerate: 0.25.0

## Development vs Production

### Development Mode
- Frontend: Hot reload with Next.js dev server
- Backend: Auto-reload with uvicorn
- Ports: 3000 (frontend), 8000 (backend)

### Production Considerations
- Frontend: Build with `npm run build`
- Backend: Use production ASGI server
- CORS: Update allowed origins
- File storage: Consider cloud storage
- Model hosting: Consider model caching strategies

## Security Notes

- **CORS**: Currently allows localhost only
- **File Upload**: No size limits enforced (add in production)
- **Rate Limiting**: Not implemented (add in production)
- **Input Validation**: Basic validation only
- **Model Safety**: Safety checker disabled for performance

## Performance Characteristics

### Frontend
- Initial load: ~1-2 seconds
- Image upload: Instant (client-side)
- Generation request: < 100ms
- Image display: < 100ms

### Backend
- Model loading: 10-30 seconds (first time)
- Image generation (GPU): 10-20 seconds
- Image generation (CPU): 1-3 minutes
- Memory usage: 4-8GB

## Extensibility Points

### Frontend
- Add image history/gallery
- Implement batch processing
- Add advanced settings UI
- Include preset prompts dropdown

### Backend
- Support multiple models
- Add image upscaling
- Implement queuing system
- Add user authentication
- Store generation history in database

### Integration
- Add WebSocket for real-time updates
- Implement progress tracking
- Add result comparison tools
- Enable style transfer options
