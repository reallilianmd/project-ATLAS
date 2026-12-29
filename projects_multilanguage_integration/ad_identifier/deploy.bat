
@echo off
title ATLAS Ad Identifier

echo Starting ATLAS Ad Identifier...

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Virtual environment not found.
    pause
    exit /b 1
)

start "" http://127.0.0.1:8000/

.venv\Scripts\python.exe -m uvicorn app:app --reload

pause
