@echo off
REM AVVIA AGENTE SOCIAL FORMbit24 - Windows
REM Basta fare doppio clic su questo file: installa tutto e genera il report.
cd /d "%~dp0"
echo == Agente social FORMbit24 ==

python --version >nul 2>&1
if errorlevel 1 (
    echo Python non trovato. Installalo da https://www.python.org/downloads/
    echo e spunta "Add Python to PATH" durante l'installazione.
    pause
    exit /b 1
)

python -c "import yt_dlp" >nul 2>&1
if errorlevel 1 (
    echo Installo yt-dlp, serve solo la prima volta...
    python -m pip install --quiet yt-dlp
)

python formbit24_social_agent.py --max 12

echo.
echo Report salvato in: %cd%\report.md
start "" report.md
pause
