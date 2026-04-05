#!/bin/bash

# ─────────────────────────────────────────
#  EchoVerse v2.0 — One-Command Launcher
# ─────────────────────────────────────────

set -e

CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
RESET='\033[0m'
BOLD='\033[1m'

echo ""
echo -e "${CYAN}${BOLD}"
echo "  ███████╗ ██████╗██╗  ██╗ ██████╗ ██╗   ██╗███████╗██████╗ ███████╗███████╗"
echo "  ██╔════╝██╔════╝██║  ██║██╔═══██╗██║   ██║██╔════╝██╔══██╗██╔════╝██╔════╝"
echo "  █████╗  ██║     ███████║██║   ██║██║   ██║█████╗  ██████╔╝███████╗█████╗  "
echo "  ██╔══╝  ██║     ██╔══██║██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗╚════██║██╔══╝  "
echo "  ███████╗╚██████╗██║  ██║╚██████╔╝ ╚████╔╝ ███████╗██║  ██║███████║███████╗"
echo "  ╚══════╝ ╚═════╝╚═╝  ╚═╝ ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝"
echo -e "${RESET}"
echo -e "  ${BOLD}AI-Personalized Storytelling Universe v2.0${RESET}"
echo "  ─────────────────────────────────────────────"
echo ""

# ── .env check ──
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}[!] .env not found — creating from template...${RESET}"
    cp .env.example .env
    echo ""
    echo -e "${RED}${BOLD}══════════════════════════════════════════════${RESET}"
    echo -e "${RED}  ACTION REQUIRED:${RESET}"
    echo -e "${RED}  Open .env and paste your GEMINI_API_KEY${RESET}"
    echo -e "${RED}  Get it free: https://aistudio.google.com/app/apikey${RESET}"
    echo -e "${RED}${BOLD}══════════════════════════════════════════════${RESET}"
    echo ""
    exit 1
fi

if grep -q "your_gemini_api_key_here" .env; then
    echo -e "${RED}[!] GEMINI_API_KEY is not set in .env${RESET}"
    echo -e "${RED}[!] Replace 'your_gemini_api_key_here' with your real key.${RESET}"
    echo -e "${RED}[!] Get it free: https://aistudio.google.com/app/apikey${RESET}"
    echo ""
    exit 1
fi

# ── Python check ──
if ! command -v python3 &>/dev/null; then
    echo -e "${RED}[!] Python 3 not found. Install from https://python.org${RESET}"
    exit 1
fi

# ── Virtualenv ──
if [ ! -d "venv" ]; then
    echo -e "${CYAN}[*] Creating virtual environment...${RESET}"
    python3 -m venv venv
fi

source venv/bin/activate

# ── Install deps ──
echo -e "${CYAN}[*] Installing dependencies (first run: 5-10 min)...${RESET}"
pip install -r requirements.txt --quiet

# ── Start backend in background ──
echo -e "${CYAN}[*] Starting EchoVerse API on port 8000...${RESET}"
cd app
uvicorn main:app --reload --port 8000 &
API_PID=$!
cd ..

# Wait for API
echo -e "${CYAN}[*] Waiting for API to boot...${RESET}"
sleep 6

# ── Start frontend ──
echo ""
echo -e "${GREEN}${BOLD}══════════════════════════════════════════════${RESET}"
echo -e "${GREEN}  ✓ App launching at:  http://localhost:8501${RESET}"
echo -e "${GREEN}  ✓ API running at:    http://localhost:8000${RESET}"
echo -e "${GREEN}  ✓ API docs at:       http://localhost:8000/docs${RESET}"
echo -e "${GREEN}${BOLD}══════════════════════════════════════════════${RESET}"
echo ""

# Open browser
if command -v xdg-open &>/dev/null; then
    xdg-open http://localhost:8501 &
elif command -v open &>/dev/null; then
    open http://localhost:8501 &
fi

cd frontend
streamlit run app.py --server.port 8501

# Cleanup on exit
trap "kill $API_PID 2>/dev/null; echo 'EchoVerse stopped.'" EXIT
