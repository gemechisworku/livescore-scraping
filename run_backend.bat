@echo off
echo ========================================
echo  LiveScore Scraper - Starting Backend
echo ========================================
echo.

cd backend

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Installing Playwright browsers...
python -m playwright install chromium

echo.
echo Starting Flask API on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python api.py

pause

