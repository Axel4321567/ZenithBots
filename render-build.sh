#!/bin/bash

# Script de instalación para Render
echo "📦 Instalando dependencias del sistema..."

# Instalar FFmpeg (necesario para reproducción de audio)
apt-get update
apt-get install -y ffmpeg

echo "✅ FFmpeg instalado correctamente"

# Instalar dependencias de Python
pip install -r requirements.txt

echo "✅ Todas las dependencias instaladas"
