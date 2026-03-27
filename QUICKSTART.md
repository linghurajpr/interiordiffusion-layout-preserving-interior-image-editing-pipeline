# InteriorDiffusion - Quick Start Guide

## Fast Setup (5 minutes)

### Step 1: Start the Backend

Open a terminal in the `backend` folder:

**macOS/Linux:**
```bash
cd backend
./start.sh
```

**Windows:**
```cmd
cd backend
start.bat
```

Wait for the model to download (first time only, ~4GB) and the server to start.

### Step 2: Start the Frontend

Open a new terminal in the project root:

```bash
npm install
npm run dev
```

### Step 3: Use the Application

1. Open http://localhost:3000 in your browser
2. Upload an interior room image
3. Enter a prompt like "modern minimalist bedroom with natural lighting"
4. Click "Generate Design"
5. Wait 10-30 seconds for the AI to process
6. Download your generated design!

## Example Prompts

- "scandinavian living room with wooden furniture and plants"
- "luxurious hotel bedroom with king size bed and chandelier"
- "modern kitchen with marble countertops and stainless steel appliances"
- "cozy reading nook with bookshelves and warm lighting"
- "industrial loft apartment with exposed brick and metal fixtures"
- "minimalist home office with white desk and natural light"

## Troubleshooting

**Backend won't start:**
- Make sure Python 3.9+ is installed: `python --version`
- Install dependencies manually: `pip install -r requirements.txt`

**Frontend won't start:**
- Make sure Node.js is installed: `node --version`
- Delete node_modules and reinstall: `rm -rf node_modules && npm install`

**Generation is slow:**
- Normal on CPU (1-3 minutes)
- Use a GPU for faster results (10-20 seconds)

**Connection error:**
- Make sure both frontend (port 3000) and backend (port 8000) are running
- Check that no other apps are using these ports

## System Requirements

**Minimum:**
- 8GB RAM
- 10GB free disk space
- CPU: Any modern processor

**Recommended:**
- 16GB RAM
- NVIDIA GPU with 6GB+ VRAM
- 10GB free disk space
- Fast internet (for first-time model download)
