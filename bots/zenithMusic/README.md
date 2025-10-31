# 🎵 ZenithMusic Bot

Bot de música profesional para Discord con soporte para YouTube y Spotify.

## ✨ Características

- ✅ Reproducción desde YouTube (URLs y búsquedas)
- ✅ Soporte para Spotify (convierte a YouTube)
- ✅ Búsqueda por texto
- ✅ Controles completos (play, pause, resume, stop)
- ✅ Comandos intuitivos con prefijo `!`
- ✅ Embed de ayuda integrado
- ✅ Manejo robusto de errores
- ✅ Configuración mediante variables de entorno

## 🎮 Comandos

| Comando | Alias | Descripción |
|---------|-------|-------------|
| `!play <url/búsqueda>` | - | Reproduce música desde YouTube o Spotify |
| `!stop` | - | Detiene la música actual |
| `!pause` | - | Pausa la reproducción |
| `!resume` | - | Reanuda la música pausada |
| `!leave` | `!disconnect`, `!dc` | Desconecta el bot del canal de voz |
| `!ping` | - | Verifica la latencia del bot |
| `!comandos` | - | Muestra la lista de comandos |

## 🚀 Uso rápido

### 1. Reproducir desde YouTube:
```
!play https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

### 2. Buscar por nombre:
```
!play Never Gonna Give You Up
```

### 3. Reproducir desde Spotify:
```
!play https://open.spotify.com/track/4cOdK2wGLETKBW3PvgPWqT
```

### 4. Controles básicos:
```
!pause       # Pausa la música
!resume      # Reanuda
!stop        # Detiene
!leave       # Desconecta el bot
```

## ⚙️ Configuración

### Requisitos previos:
1. **Python 3.8+** ✅ (instalado)
2. **FFmpeg** - [Descargar aquí](https://ffmpeg.org/download.html)
3. **Librerías de Python** ✅ (instaladas)

### Variables de entorno (.env):
El bot ya está configurado con tus credenciales en el archivo `.env` en la raíz del proyecto:

```env
# Token del bot
ZENITH_MUSIC_BOT_TOKEN=tu_token_aqui

# Spotify API (opcional)
SPOTIFY_CLIENT_ID=tu_client_id
SPOTIFY_CLIENT_SECRET=tu_client_secret
```

### Verificar FFmpeg:
```bash
ffmpeg -version
```

Si no está instalado:
- **Windows**: Descarga desde [ffmpeg.org](https://ffmpeg.org), extrae y añade al PATH
- **Linux**: `sudo apt install ffmpeg`
- **Mac**: `brew install ffmpeg`

## 🏃 Ejecutar el bot

### Método 1: Directamente
```bash
# Desde la raíz del proyecto
python bots/zenithMusic/zenithMusic.py
```

### Método 2: Con el manager
```bash
# Desde la raíz del proyecto
python scripts/bot-manager.py start python zenithMusic
```

### Método 3: Desde este directorio
```bash
# Asegúrate de activar el entorno virtual
cd bots/zenithMusic
python zenithMusic.py
```

## 📁 Estructura

```
zenithMusic/
├── zenithMusic.py       # Bot original con credenciales migridas a .env
├── README.md            # Este archivo
└── [migrado a python-bots/zenithMusic/]
    ├── main.py          # Versión refactorizada del bot
    └── config.py        # Configuración avanzada
```

## 🔧 Personalización

### Cambiar el prefijo:
```python
# En zenithMusic.py, línea 42
bot = commands.Bot(command_prefix="!", intents=intents)
# Cambia "!" por el prefijo que desees
```

### Modificar mensajes:
Busca las líneas con `await ctx.send()` y personaliza los mensajes.

### Añadir comandos:
```python
@bot.command()
async def mi_comando(ctx):
    """Descripción de tu comando."""
    await ctx.send("¡Hola!")
```

## 🐛 Solución de problemas

### Error: "No module named 'discord'"
```bash
# Activar entorno virtual
.\\venv\\Scripts\\Activate.ps1

# Verificar instalación
pip list | grep discord
```

### Error: "FFmpeg not found"
- Descarga e instala FFmpeg
- Asegúrate de añadirlo al PATH del sistema
- Reinicia la terminal

### Bot no reproduce audio
1. Verifica que FFmpeg esté instalado
2. Comprueba permisos del bot en Discord
3. Asegúrate de estar en un canal de voz
4. Revisa la URL proporcionada

### Error de Spotify
- Las credenciales de Spotify son opcionales
- Si no las tienes, el bot funcionará solo con YouTube
- Verifica que las credenciales en `.env` sean correctas

## 📊 Estado del bot

- ✅ Bot completamente funcional
- ✅ Credenciales migradas a .env
- ✅ Soporte para YouTube y Spotify
- ✅ Manejo de errores implementado
- ✅ Comandos adicionales añadidos

## 🔄 Migración completada

Tu bot original ha sido:
1. ✅ Migrado para usar variables de entorno (.env)
2. ✅ Mejorado con mejor manejo de errores
3. ✅ Extendido con comandos adicionales (pause, resume, ping, comandos)
4. ✅ Integrado en la estructura modular de ZenithBots

## 📝 Próximas mejoras sugeridas

- [ ] Sistema de cola de reproducción
- [ ] Comando de volumen
- [ ] Comando de skip con votación
- [ ] Loop/repetir canciones
- [ ] Playlist completas
- [ ] Panel de control web
- [ ] Comandos slash (/)

## 🤝 Soporte

Si encuentras algún problema:
1. Verifica que todas las dependencias estén instaladas
2. Comprueba que el archivo `.env` existe y tiene las credenciales
3. Asegúrate de que FFmpeg esté instalado
4. Revisa los logs del bot para más detalles

---

**Desarrollado por TheYa** | ZenithBots Project