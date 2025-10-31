# 🚀 Guía de Despliegue en Render

## 📋 Pasos para Desplegar ZenithMusic en Render

### 1️⃣ Preparación del Repositorio

Asegúrate de que estos archivos estén en tu repositorio:
- ✅ `requirements.txt` - Dependencias de Python
- ✅ `runtime.txt` - Versión de Python
- ✅ `start.sh` - Comando de inicio
- ✅ `render-build.sh` - Script de instalación
- ✅ `.env` - Variables de entorno (NO subir a GitHub)

### 2️⃣ Configuración en Render

1. **Ve a [render.com](https://render.com)** y crea una cuenta

2. **Crear un nuevo Web Service:**
   - Click en "New +" → "Background Worker"
   - Conecta tu repositorio de GitHub: `Axel4321567/ZenithBots`
   - Branch: `main`

3. **Configuración del servicio:**
   ```
   Name: zenithmusic-bot
   Region: Frankfurt (EU Central) - o la que tengas configurada
   Branch: main
   Runtime: Python 3
   
   Build Command:
   chmod +x render-build.sh && ./render-build.sh
   
   Start Command:
   python bots/zenithMusic/zenithMusic.py
   ```

4. **Variables de Entorno:**
   
   En la sección "Environment" → "Add Environment Variable", añade:
   
   ```
   ZENITH_MUSIC_BOT_TOKEN=tu_token_de_discord_aqui
   
   SPOTIFY_CLIENT_ID=tu_spotify_client_id
   
   SPOTIFY_CLIENT_SECRET=tu_spotify_client_secret
   ```
   
   ⚠️ **IMPORTANTE:** Usa TUS credenciales reales, no las de ejemplo

5. **Plan:**
   - Selecciona el plan "Free" (suficiente para empezar)
   - Nota: El plan gratuito tiene limitaciones de tiempo de actividad

### 3️⃣ Despliegue

1. Click en "Create Web Service"
2. Render automáticamente:
   - Clonará tu repositorio
   - Instalará FFmpeg
   - Instalará las dependencias de Python
   - Iniciará el bot

### 4️⃣ Monitoreo

- **Ver logs:** Ve a "Logs" en el dashboard de Render
- **Deberías ver:**
  ```
  📁 Buscando .env en: ...
  ✅ Archivo .env encontrado
  ✅ Spotify API configurada correctamente
  ✅ FFmpeg encontrado en: ...
  🚀 Iniciando ZenithMusic...
  ✅ Bot conectado como ZenithMusic#9128
  ```

### 5️⃣ Configuración Adicional (Opcional)

**Para mantener el bot activo 24/7:**
- El plan gratuito tiene limitaciones
- Considera actualizar al plan "Starter" ($7/mes) para 24/7 uptime
- O usa un servicio como UptimeRobot para hacer ping al bot

**Healthcheck endpoint (opcional):**
Si Render requiere un endpoint HTTP, puedes añadir uno al bot.

### ⚠️ Importante

1. **NO subas el archivo `.env` a GitHub**
   - Asegúrate de que `.gitignore` contiene `.env`
   
2. **FFmpeg en Render:**
   - El script `render-build.sh` instala FFmpeg automáticamente
   - No necesitas configuración adicional

3. **Variables de entorno:**
   - TODAS las variables deben estar en Render
   - El bot las leerá automáticamente

### 🔧 Solución de Problemas

**Error: "FFmpeg not found"**
- Verifica que `render-build.sh` se ejecutó correctamente
- Revisa los logs de build

**Error: "Token not found"**
- Verifica que las variables de entorno estén configuradas en Render
- Asegúrate de que los nombres sean exactos

**El bot no se conecta:**
- Verifica el token de Discord
- Revisa los logs en Render

### 📝 Comandos útiles

**Ver logs en tiempo real:**
```bash
# En el dashboard de Render, ve a "Logs"
```

**Reiniciar el bot:**
```bash
# En Render: "Manual Deploy" → "Clear build cache & deploy"
```

### 🎉 ¡Listo!

Tu bot debería estar funcionando en Render. Prueba en Discord:
```
!play despacito
!comandos
!ping
```

---

## 📚 Recursos Adicionales

- [Documentación de Render](https://render.com/docs)
- [Discord.py Docs](https://discordpy.readthedocs.io/)
- [Repositorio del proyecto](https://github.com/Axel4321567/ZenithBots)

## 💡 Tips

1. **Logs:** Revisa los logs frecuentemente para detectar errores
2. **Actualizaciones:** Cada push a `main` desplegará automáticamente
3. **Monitoreo:** Considera usar servicios de monitoreo para estar al tanto del estado del bot
