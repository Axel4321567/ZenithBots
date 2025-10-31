# 🎵 Music Bot

Bot de música para Discord con soporte para YouTube y Spotify usando Python.

## 🚀 Características

- ✅ Reproducción desde YouTube
- ✅ Búsqueda en Spotify (convierte a YouTube)
- ✅ Sistema de queue/cola
- ✅ Comandos de control (play, pause, stop, skip)
- ✅ Soporte para FFmpeg
- ✅ Comandos con prefijo (!comando)

## 📋 Requisitos

### Software necesario:
1. **Python 3.8+** (tienes 3.13.5 ✅)
2. **FFmpeg** - [Descargar aquí](https://ffmpeg.org/download.html)
3. **Librerías de Python** (ya instaladas ✅)

### APIs opcionales:
- **Spotify API** (para búsquedas en Spotify)

## ⚙️ Configuración

### 1. Variables de entorno
Añade estas variables en tu archivo `.env` (en la raíz del proyecto):

```env
# Bot de música
MUSIC_BOT_TOKEN=tu_token_del_bot_aqui

# Spotify API (opcional)
SPOTIFY_CLIENT_ID=tu_client_id_de_spotify
SPOTIFY_CLIENT_SECRET=tu_client_secret_de_spotify
```

### 2. Obtener token del bot de Discord
1. Ve a [Discord Developer Portal](https://discord.com/developers/applications)
2. Crea una nueva aplicación
3. Ve a la sección "Bot"
4. Copia el token y añádelo al .env

### 3. Configurar Spotify (opcional)
1. Ve a [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Crea una nueva app
3. Copia Client ID y Client Secret al .env

### 4. Instalar FFmpeg
**En Windows:**
- Descarga FFmpeg desde [ffmpeg.org](https://ffmpeg.org/download.html)
- Extrae el archivo y añade la carpeta `bin` al PATH del sistema

**Verificar instalación:**
```bash
ffmpeg -version
```

## 🎮 Comandos disponibles

| Comando | Alias | Descripción |
|---------|-------|-------------|
| `!play <url/búsqueda>` | `!p` | Reproduce música desde YouTube o busca |
| `!stop` | - | Detiene la música y desconecta el bot |
| `!pause` | - | Pausa la reproducción actual |
| `!resume` | - | Reanuda la reproducción |
| `!skip` | - | Salta a la siguiente canción |
| `!queue` | `!q` | Muestra la cola de reproducción |

## 🚀 Cómo ejecutar

### Desde el directorio del proyecto:
```bash
# Activar entorno virtual
.\\venv\\Scripts\\Activate.ps1

# Ejecutar el bot
python bots/python-bots/music-bot/main.py
```

### O usando el script de Python:
```bash
C:/Users/TheYa/Documents/Git/ZenithBots/venv/Scripts/python.exe bots/python-bots/music-bot/main.py
```

## 🔧 Personalización

### Modificar configuración
Edita `config.py` para cambiar:
- Prefijo de comandos
- Mensajes del bot
- Configuración de audio
- Emojis utilizados

### Añadir nuevos comandos
1. Abre `main.py`
2. Añade nuevas funciones con el decorador `@commands.command()`
3. Registra el comando en `setup_commands()`

## 📁 Estructura

```
music-bot/
├── main.py          # Archivo principal del bot
├── config.py        # Configuración del bot
└── README.md        # Este archivo
```

## 🐛 Solución de problemas

### El bot no se conecta
- Verifica que el token sea correcto
- Asegúrate de que el bot tenga permisos en el servidor

### No reproduce audio
- Verifica que FFmpeg esté instalado correctamente
- Comprueba que el bot tenga permisos de voz

### Error con Spotify
- Las credenciales de Spotify son opcionales
- Si no las tienes, el bot seguirá funcionando con YouTube

## 📝 Próximas características

- [ ] Comandos slash (/)
- [ ] Interfaz web de control
- [ ] Soporte para playlists
- [ ] Sistema de votación para skip
- [ ] Comando de loop/repetir
- [ ] Comando de shuffle/aleatorio
- [ ] Soporte para SoundCloud

## 🤝 Contribuir

1. Haz fork del proyecto
2. Crea una rama para tu feature
3. Realiza tus cambios
4. Haz commit y push
5. Crea un Pull Request