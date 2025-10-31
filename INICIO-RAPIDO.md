# 🚀 Guía Rápida - ZenithBots

## ✅ Estado actual del proyecto

Tu proyecto **ZenithBots** está completamente configurado y listo para usar:

### Bots disponibles:
1. **ZenithMusic** 🎵 (Tu bot principal - Python)
   - Ubicación: `bots/zenithMusic/zenithMusic.py`
   - Estado: ✅ Funcional y mejorado
   - Características: YouTube + Spotify + Búsquedas

2. **music-bot** 🎶 (Bot de referencia - Python)
   - Ubicación: `bots/python-bots/music-bot/main.py`
   - Estado: ✅ Plantilla avanzada con queue system

## 🏃 Cómo ejecutar ZenithMusic AHORA

### Método más rápido:
```bash
# Opción 1: Doble clic en el archivo
start-zenithMusic.bat

# Opción 2: Desde la terminal
python bots\zenithMusic\zenithMusic.py
```

### Si hay errores:
```bash
# 1. Activar entorno virtual
.\\venv\\Scripts\\Activate.ps1

# 2. Verificar librerías
pip list

# 3. Ejecutar bot
python bots\zenithMusic\zenithMusic.py
```

## 🎮 Comandos de tu bot

Una vez que el bot esté corriendo en Discord:

```
!play Never Gonna Give You Up    → Busca y reproduce
!play https://youtu.be/...        → Reproduce desde YouTube
!play https://open.spotify.com... → Reproduce desde Spotify

!pause    → Pausa la música
!resume   → Reanuda
!stop     → Detiene
!leave    → Desconecta el bot
!ping     → Verifica latencia
!comandos → Muestra ayuda
```

## ⚙️ Configuración importante

### Tu archivo .env ya está configurado con:
- ✅ `ZENITH_MUSIC_BOT_TOKEN` - Token de Discord
- ✅ `SPOTIFY_CLIENT_ID` - ID de Spotify
- ✅ `SPOTIFY_CLIENT_SECRET` - Secret de Spotify

**⚠️ IMPORTANTE**: El archivo `.env` contiene tus credenciales y ya está en `.gitignore` para protegerlo.

## 📁 Estructura de tu proyecto

```
ZenithBots/
├── bots/
│   ├── zenithMusic/              ← TU BOT PRINCIPAL
│   │   ├── zenithMusic.py        ← Bot mejorado con .env
│   │   └── README.md             ← Documentación completa
│   └── python-bots/
│       ├── zenithMusic/          ← Versión refactorizada (opcional)
│       └── music-bot/            ← Bot de referencia
├── venv/                         ← Entorno virtual de Python
├── .env                          ← TUS CREDENCIALES (protegido)
├── .env.example                  ← Plantilla de ejemplo
├── start-zenithMusic.bat         ← INICIO RÁPIDO
├── requirements.txt              ← Dependencias de Python
└── README.md                     ← Documentación principal
```

## ✨ Mejoras aplicadas a tu bot

Tu bot original `zenithMusic.py` ha sido mejorado con:

1. ✅ **Seguridad**: Credenciales movidas a `.env`
2. ✅ **Validación**: Verifica que el token exista antes de iniciar
3. ✅ **Manejo de errores**: Mensajes claros si algo falla
4. ✅ **Comandos extra**: pause, resume, ping, comandos
5. ✅ **Búsqueda mejorada**: Ahora busca por texto en YouTube
6. ✅ **Soporte opcional de Spotify**: Funciona sin él si no está configurado

## 🔧 Herramientas disponibles

### Manager de bots (Python):
```bash
python scripts/bot-manager.py list      # Ver todos los bots
python scripts/bot-manager.py validate  # Verificar entorno
python scripts/bot-manager.py start python zenithMusic
```

### Scripts de inicio rápido:
```bash
start-zenithMusic.bat    # Windows - Inicio rápido
```

## 🐛 Solución de problemas

### Error: "Module not found"
```bash
pip install discord.py yt-dlp spotipy ffmpeg-python python-dotenv
```

### Error: "FFmpeg not found"
1. Descarga FFmpeg: https://ffmpeg.org/download.html
2. Extrae y añade al PATH
3. Reinicia la terminal
4. Verifica: `ffmpeg -version`

### Bot no se conecta:
1. Verifica el token en `.env`
2. Comprueba que el archivo `.env` existe
3. Asegúrate de que el bot tiene permisos en Discord

### No reproduce audio:
1. Verifica que FFmpeg esté instalado
2. Comprueba que estás en un canal de voz
3. Asegúrate de que el bot tiene permisos de voz

## 📝 Próximos pasos sugeridos

1. **Probar el bot**: Ejecuta y prueba todos los comandos
2. **Personalizar**: Modifica mensajes y añade comandos
3. **Sistema de cola**: Implementa queue para múltiples canciones
4. **Comandos slash**: Migra a comandos slash (/)
5. **Dashboard web**: Crea una interfaz web de control

## 🎯 Recursos útiles

- **Discord Developer Portal**: https://discord.com/developers/applications
- **Spotify Developer**: https://developer.spotify.com/dashboard
- **FFmpeg Download**: https://ffmpeg.org/download.html
- **discord.py Docs**: https://discordpy.readthedocs.io/
- **yt-dlp Docs**: https://github.com/yt-dlp/yt-dlp

## 💡 Tips

1. **Desarrollo**: Usa el bot de `python-bots/music-bot/` como referencia para features avanzadas
2. **Backup**: Tu bot original está en `bots/zenithMusic/` sin cambios destructivos
3. **Logs**: Revisa los mensajes en consola para debugging
4. **Testing**: Prueba primero en un servidor de prueba privado

## 🤝 Soporte

Si necesitas ayuda:
1. Lee el README de tu bot: `bots/zenithMusic/README.md`
2. Revisa la documentación principal: `README.md`
3. Consulta los logs del bot en la terminal
4. Verifica que todas las dependencias estén instaladas

---

✅ **Tu bot ZenithMusic está listo para usar**
🎵 **¡Disfruta tu bot de música!**

Última actualización: 30 de octubre de 2025