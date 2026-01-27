#!/bin/bash

echo "🚀 LumiFix Quick Start"
echo "====================="
echo ""

if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "❌ Error: Please run from lumifix root directory"
    exit 1
fi

echo "📦 Setting up Backend..."
cd backend
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate
pip install -q -r requirements.txt

echo "📦 Setting up Frontend..."
cd ../frontend
if [ ! -d "node_modules" ]; then
    npm install
fi

echo ""
echo "🚀 Starting LumiFix..."
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop"
echo ""

cd ../backend
source venv/bin/activate
python -m app.main &
BACKEND_PID=$!

sleep 3

cd ../frontend
npm run dev &
FRONTEND_PID=$!

trap "echo ''; echo 'Stopping...'; kill $BACKEND_PID $FRONTEND_PID; exit 0" INT

wait
