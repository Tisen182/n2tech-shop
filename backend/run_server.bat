<<<<<<< HEAD
@echo off
REM N2TECH Backend Server Runner for Windows

echo Starting N2TECH API Server...
echo.
echo FastAPI server will start on http://localhost:8000
echo API documentation available at http://localhost:8000/docs
echo.

call .venv\Scripts\activate.bat
python -m uvicorn main:app --reload --port 8000

pause
=======
@echo off
REM N2TECH Backend Server Runner for Windows

echo Starting N2TECH API Server...
echo.
echo FastAPI server will start on http://localhost:8000
echo API documentation available at http://localhost:8000/docs
echo.

call .venv\Scripts\activate.bat
python -m uvicorn main:app --reload --port 8000

pause
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
