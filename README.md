# LumiFix ✨

**AI-Powered Photo Enhancement App**

Transform your photos with AI magic. Restore old photos, enhance lighting, and bring crystal clarity to your memories.

## Features

- 🔆 Smart Lighting Enhancement
- 👤 Face Preservation
- 🔍 Crystal Clear Upscaling
- 📱 Progressive Web App (installable)
- 🔒 Privacy-First (no image storage)

## Quick Start

```bash
# Backend
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m app.main

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

## Tech Stack

- **Frontend:** React + Vite
- **Backend:** FastAPI + Python
- **AI:** PIL/Pillow (ready for GFPGAN, Real-ESRGAN)
- **PWA:** Service Worker + Manifest

## Deploy

- **Frontend:** Vercel/Netlify
- **Backend:** Render/Fly.io

See full documentation in the project files.

## License

Apache 2.0
