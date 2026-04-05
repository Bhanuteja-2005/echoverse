@echo off
title EchoVerse Launcher
color 0A

echo.
echo  ███████╗ ██████╗██╗  ██╗ ██████╗ ██╗   ██╗███████╗██████╗ ███████╗███████╗
echo  ██╔════╝██╔════╝██║  ██║██╔═══██╗██║   ██║██╔════╝██╔══██╗██╔════╝██╔════╝
echo  █████╗  ██║     ███████║██║   ██║██║   ██║█████╗  ██████╔╝███████╗█████╗
echo  ██╔══╝  ██║     ██╔══██║██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗╚════██║██╔══╝
echo  ███████╗╚██████╗██║  ██║╚██████╔╝ ╚████╔╝ ███████╗██║  ██║███████║███████╗
echo  ╚══════╝ ╚═════╝╚═╝  ╚═╝ ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝
echo.
echo  AI-Personalized Storytelling Universe v2.0
echo  ─────────────────────────────────────────────
echo.

:: ── Check .env ──
if not exist ".env" (
    echo  [!] .env file not found.
    echo  [!] Copying .env.example to .env ...
    copy .env.example .env >nul
    echo.
    echo  ══════════════════════════════════════════════
    echo   ACTION REQUIRED:
    echo   Open .env and paste your GEMINI_API_KEY
    echo   Get it free at: https://aistudio.google.com
    echo  ══════════════════════════════════════════════
    echo.
    pause
    exit /b 1
)

:: Check if key is still placeholder
findstr /C:"your_gemini_api_key_here" .env >nul
if %errorlevel%==0 (
    echo  [!] GEMINI_API_KEY is not set in .env
    echo  [!] Open .env and replace 'your_gemini_api_key_here' with your real key.
    echo  [!] Get it free at: https://aistudio.google.com/app/apikey
    echo.
    pause
    exit /b 1
)

:: ── Check Python ──
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  [!] Python not found. Download from https://python.org
    pause
    exit /b 1
)

:: ── Create virtualenv if missing ──
if not exist "venv\" (
    echo  [*] Creating virtual environment...
    python -m venv venv
)

:: ── Activate venv ──
call venv\Scripts\activate.bat

:: ── Install dependencies ──
echo  [*] Installing dependencies (first run takes 5-10 min)...
pip install -r requirements.txt --quiet

:: ── Start backend in new window ──
echo.
echo  [*] Starting EchoVerse API (backend)...
start "EchoVerse API" cmd /k "cd /d %~dp0 && call venv\Scripts\activate.bat && cd app && uvicorn main:app --reload --port 8000"

:: Wait for backend to boot
echo  [*] Waiting for API to start...
timeout /t 5 /nobreak >nul

:: ── Start frontend ──
echo  [*] Starting EchoVerse Frontend...
echo.
echo  ══════════════════════════════════════════════
echo   App is launching at: http://localhost:8501
echo   API running at:      http://localhost:8000
echo   API docs at:         http://localhost:8000/docs
echo  ══════════════════════════════════════════════
echo.
start "" "http://localhost:8501"
cd frontend && streamlit run app.py --server.port 8501

pause
