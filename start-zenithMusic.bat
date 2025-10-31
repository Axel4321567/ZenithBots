@echo off
echo.
echo ========================================
echo   ZenithMusic Bot - Inicio Rapido
echo ========================================
echo.

REM Activar entorno virtual
echo [1/3] Activando entorno virtual...
call venv\Scripts\activate.bat

REM Verificar dependencias
echo [2/3] Verificando dependencias...
python -c "import discord, yt_dlp, spotipy" 2>nul
if errorlevel 1 (
    echo.
    echo [!] Instalando dependencias faltantes...
    pip install -q discord.py yt-dlp spotipy ffmpeg-python python-dotenv
    echo [OK] Dependencias instaladas
)

REM Ejecutar bot
echo [3/3] Iniciando ZenithMusic...
echo.
python bots\zenithMusic\zenithMusic.py

pause