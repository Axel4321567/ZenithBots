# ZenithBots 🤖

Una colección modular de bots para Discord desarrollada de manera organizada y escalable, con soporte para **Node.js** y **Python**.

## 📁 Estructura del Proyecto

```
ZenithBots/
├── bots/                   # Directorio principal de bots
│   ├── example-bot/        # Bot de ejemplo (Node.js)
│   │   ├── commands/       # Comandos específicos del bot
│   │   ├── events/         # Eventos específicos del bot
│   │   ├── config/         # Configuración del bot
│   │   ├── index.js        # Punto de entrada del bot
│   │   └── package.json    # Dependencias específicas del bot
│   ├── python-bots/        # Bots desarrollados en Python
│   │   ├── music-bot/      # Bot de música con yt-dlp y Spotify
│   │   │   ├── main.py     # Archivo principal
│   │   │   ├── config.py   # Configuración
│   │   │   └── README.md   # Documentación específica
│   │   └── otro-bot-py/    # Otro bot de Python
│   └── otro-bot/           # Otro bot (Node.js)
├── shared/                 # Código compartido entre bots
│   ├── utils/              # Utilidades comunes
│   ├── database/           # Modelos y conexión a base de datos
│   └── middleware/         # Middleware compartido
├── config/                 # Configuraciones globales
├── scripts/                # Scripts de gestión y deployment
├── docs/                   # Documentación
├── venv/                   # Entorno virtual de Python
├── package.json            # Dependencias de Node.js
├── requirements.txt        # Dependencias de Python
└── .env.example            # Variables de entorno de ejemplo
```

## 🚀 Cómo empezar

### 1. **Configurar entorno:**

**Para bots de Node.js:**
```bash
npm install
```

**Para bots de Python:**
```bash
# Activar entorno virtual
.\\venv\\Scripts\\Activate.ps1

# Verificar instalación
pip list
```

### 2. **Configurar variables de entorno:**
```bash
# Copia el archivo de ejemplo
copy .env.example .env

# Edita .env y añade tus tokens
```

### 3. **Crear nuevos bots:**

**Bot de Node.js:**
```bash
node scripts/create-bot.js nombre-del-bot
```

**Bot de Python:**
```bash
# Usa el bot de música como plantilla
cp -r bots/python-bots/music-bot bots/python-bots/mi-nuevo-bot
```

### 4. **Ejecutar bots:**

**Node.js:**
```bash
npm run start:bot -- nombre-del-bot
```

**Python:**
```bash
python scripts/bot-manager.py start python music-bot
```

## 🎵 ZenithMusic Bot (Tu bot principal)

**ZenithMusic** es tu bot de música profesional completamente funcional con:

- ✅ **YouTube**: Reproducción desde URLs y búsquedas por nombre
- ✅ **Spotify**: Integración completa (convierte a YouTube)
- ✅ **Controles**: Play, pause, resume, stop, leave
- ✅ **Búsqueda inteligente**: Busca automáticamente en YouTube
- ✅ **FFmpeg**: Procesamiento de audio de alta calidad
- ✅ **Configuración segura**: Credenciales en archivo .env

### 🚀 Inicio rápido de ZenithMusic:

**Opción 1 - Doble clic:**
```
start-zenithMusic.bat
```

**Opción 2 - Terminal:**
```bash
python bots/zenithMusic/zenithMusic.py
```

**Opción 3 - Manager:**
```bash
python scripts/bot-manager.py start python zenithMusic
```

### Librerías instaladas:
- `discord.py` - API de Discord para Python
- `yt-dlp` - Descarga y extracción de YouTube
- `spotipy` - API de Spotify
- `ffmpeg-python` - Procesamiento de audio
- `python-dotenv` - Variables de entorno

### Comandos del bot de música:
```
!play <url/búsqueda>  # Reproducir música
!pause                # Pausar
!resume               # Reanudar
!stop                 # Detener y desconectar
!skip                 # Saltar canción
!queue                # Ver cola de reproducción
```

## 🛠 Herramientas de Gestión

### Manager de Python:
```bash
# Listar todos los bots
python scripts/bot-manager.py list

# Validar entorno
python scripts/bot-manager.py validate

# Iniciar bot específico
python scripts/bot-manager.py start python music-bot
```

### Manager de Node.js:
```bash
# Iniciar todos los bots
npm start

# Iniciar bot específico
npm run start:bot -- example-bot

# Modo desarrollo
npm run dev
```

## 📝 Crear nuevos bots

### Bot de Node.js:
Cada bot debe seguir esta estructura:
```
mi-bot/
├── commands/           # Comandos slash del bot
├── events/             # Manejadores de eventos
├── config/             # Configuración específica
├── index.js            # Archivo principal
└── package.json        # Dependencias específicas (opcional)
```

### Bot de Python:
Estructura recomendada:
```
mi-bot-python/
├── main.py             # Archivo principal
├── config.py           # Configuración del bot
├── utils/              # Utilidades específicas (opcional)
└── README.md           # Documentación
```

## ⚙️ Configuración avanzada

### Variables de entorno necesarias:

```env
# Bots de Node.js
EXAMPLE_BOT_TOKEN=token_del_bot_ejemplo

# Bot de música (Python)
MUSIC_BOT_TOKEN=token_del_bot_de_musica

# Spotify API (opcional para música)
SPOTIFY_CLIENT_ID=tu_client_id
SPOTIFY_CLIENT_SECRET=tu_client_secret

# Base de datos
MONGODB_URI=mongodb://localhost:27017/zenithbots

# Desarrolladores
DEVELOPER_IDS=tu_user_id,otro_user_id
```

### Requisitos del sistema:

**Para todos los bots:**
- Node.js 16+ (para bots de Node.js)
- Python 3.8+ (para bots de Python)

**Para el bot de música:**
- FFmpeg instalado y en PATH
- Conexión a internet estable

## 🔧 Desarrollo

### Scripts disponibles:
- `npm run dev` - Modo desarrollo con recarga automática
- `npm run lint` - Verificar código
- `npm test` - Ejecutar tests
- `npm run start:bot -- <nombre>` - Ejecutar bot específico

### Comandos de Python:
```bash
# Activar entorno
.\\venv\\Scripts\\Activate.ps1

# Instalar nueva librería
pip install nueva-libreria

# Actualizar requirements.txt
pip freeze > requirements.txt
```

## 📚 Ejemplos de uso

### Crear y ejecutar bot de Node.js:
```bash
# 1. Crear el bot
node scripts/create-bot.js mi-bot-genial

# 2. Añadir token al .env
echo "MI_BOT_GENIAL_TOKEN=tu_token" >> .env

# 3. Personalizar comandos en bots/mi-bot-genial/commands/

# 4. Ejecutar
npm run start:bot -- mi-bot-genial
```

### Personalizar bot de música:
```python
# En bots/python-bots/music-bot/config.py
MUSIC_BOT_CONFIG = {
    'prefix': '!',  # Cambiar prefijo
    'audio': {
        'volume': 0.8,  # Subir volumen por defecto
    }
}
```

## 🐛 Solución de problemas

### Bot no se conecta:
1. Verifica el token en `.env`
2. Comprueba permisos del bot en Discord
3. Revisa la conexión a internet

### Error con Python:
1. Activa el entorno virtual: `.\\venv\\Scripts\\Activate.ps1`
2. Verifica instalación: `python scripts/bot-manager.py validate`
3. Reinstala dependencias: `pip install -r requirements.txt`

### Error con FFmpeg:
1. Descarga FFmpeg desde [ffmpeg.org](https://ffmpeg.org)
2. Añade al PATH del sistema
3. Verifica: `ffmpeg -version`

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

---

## 🎯 Próximas características

- [ ] Dashboard web para gestionar bots
- [ ] Comandos slash para Python
- [ ] Sistema de plugins compartidos
- [ ] Integración con más APIs de música
- [ ] Comando de setup automático
- [ ] Docker containerization
- [ ] CI/CD con GitHub Actions