#!/bin/bash

# N2TECH Backend Server Runner for macOS/Linux

echo "Starting N2TECH API Server..."
echo ""
echo "FastAPI server will start on http://localhost:8000"
echo "API documentation available at http://localhost:8000/docs"
echo ""

source .venv/bin/activate
python -m uvicorn main:app --reload --port 8000
