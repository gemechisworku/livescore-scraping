@echo off
echo =========================================
echo  LiveScore Scraper - Starting Frontend
echo =========================================
echo.

cd frontend

echo Installing dependencies...
call npm install

echo.
echo Starting React app on http://localhost:3000
echo The app will open in your browser automatically
echo Press Ctrl+C to stop the server
echo.

call npm start

pause

