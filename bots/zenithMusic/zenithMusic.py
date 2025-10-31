import discord
from discord.ext import commands
import yt_dlp
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno desde .env (busca en la raíz del proyecto)
project_root = Path(__file__).parent.parent.parent
env_path = project_root / '.env'

print(f"📁 Buscando .env en: {env_path}")
if env_path.exists():
    print("✅ Archivo .env encontrado")
    load_dotenv(dotenv_path=env_path)
else:
    print(f"❌ Archivo .env NO encontrado en: {env_path}")
    print("Creando archivo .env de ejemplo...")

# -------------------------------------------------------------
# ⚙️ CONFIGURACIÓN DEL BOT
# -------------------------------------------------------------
DISCORD_TOKEN = os.getenv('ZENITH_MUSIC_BOT_TOKEN')
SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID')
SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET')

# Validar que el token exista
if not DISCORD_TOKEN:
    print("\n❌ ERROR: ZENITH_MUSIC_BOT_TOKEN no encontrado en .env")
    print(f"Ubicación del .env: {env_path}")
    print("\nAsegúrate de que el archivo .env contiene:")
    print("ZENITH_MUSIC_BOT_TOKEN=tu_token_aqui")
    exit(1)

# Configurar acceso a la API de Spotify (opcional)
sp = None
if SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET:
    try:
        sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_CLIENT_SECRET
        ))
        print("✅ Spotify API configurada correctamente")
    except Exception as e:
        print(f"⚠️ Error configurando Spotify: {e}")
        print("El bot funcionará sin soporte para Spotify")
else:
    print("⚠️ Credenciales de Spotify no encontradas")
    print("El bot funcionará solo con YouTube")

# Configuración del bot de Discord
intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Configurar ruta de FFmpeg
FFMPEG_PATH = r"C:\ffmpeg\bin\ffmpeg.exe"
if not os.path.exists(FFMPEG_PATH):
    print(f"⚠️ FFmpeg no encontrado en: {FFMPEG_PATH}")
    print("Intentando buscar en PATH del sistema...")
else:
    print(f"✅ FFmpeg encontrado en: {FFMPEG_PATH}")

# -------------------------------------------------------------
# 🎧 FUNCIONES AUXILIARES
# -------------------------------------------------------------

def obtener_audio_youtube(url):
    """Obtiene el stream URL de audio desde una URL de YouTube."""
    try:
        # Limpiar URL de prefijos extraños como "song:", "video:", etc.
        if ':' in url and not url.startswith(('http://', 'https://')):
            parts = url.split(':', 1)
            if len(parts) > 1 and parts[1].startswith(('http://', 'https://')):
                url = parts[1]
                print(f"⚠️ URL limpiada de prefijo '{parts[0]}:'")
        
        ydl_opts = {
            "format": "bestaudio[ext=m4a]/bestaudio[ext=webm]/bestaudio/best",
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "nocheckcertificate": True,
            "extract_flat": False,
            "audioquality": 0,  # Mejor calidad (0-9, donde 0 es la mejor)
            "prefer_ffmpeg": True,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "best",
            }]
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"🔎 Extrayendo audio de: {url}")
            info = ydl.extract_info(url, download=False)
            
            title = info.get('title', 'Título desconocido')
            print(f"📹 Encontrado: {title}")
            
            # Buscar URL válida en formats
            formats = info.get('formats', [])
            stream_url = None
            
            # Priorizar audio-only formats
            for fmt in formats:
                if fmt.get('acodec') != 'none' and fmt.get('vcodec') == 'none':
                    url_candidate = fmt.get('url')
                    if url_candidate and url_candidate.startswith('http'):
                        stream_url = url_candidate
                        print(f"✅ Audio format encontrado")
                        break
            
            # Si no hay audio-only, buscar cualquier formato con audio
            if not stream_url:
                for fmt in formats:
                    if fmt.get('acodec') != 'none':
                        url_candidate = fmt.get('url')
                        if url_candidate and url_candidate.startswith('http'):
                            stream_url = url_candidate
                            print(f"✅ Format con audio encontrado")
                            break
            
            if stream_url:
                print(f"✅ Stream URL: {stream_url[:80]}...")
                return stream_url, title
            else:
                print(f"❌ No se encontró URL válida")
                return None, None
                
    except Exception as e:
        print(f"❌ Error extrayendo audio: {e}")
        import traceback
        traceback.print_exc()
        return None, None

def buscar_en_youtube(query):
    """Busca una canción por nombre y devuelve el audio URL y título."""
    try:
        ydl_opts = {
            "format": "bestaudio[ext=m4a]/bestaudio[ext=webm]/bestaudio/best",
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
            "default_search": "ytsearch1",
            "extract_flat": False,
            "audioquality": 0,  # Mejor calidad
            "prefer_ffmpeg": True
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"🔎 Buscando: {query}")
            
            # Buscar en YouTube
            info = ydl.extract_info(f"ytsearch1:{query}", download=False)
            
            if info and 'entries' in info and len(info['entries']) > 0:
                video = info['entries'][0]
                
                # Obtener webpage_url y limpiarla de cualquier prefijo extraño
                video_url = video.get('webpage_url') or video.get('url') or video.get('id')
                
                # Limpiar la URL de prefijos como "song:", "video:", etc.
                if video_url and ':' in video_url:
                    # Si tiene un prefijo antes de http/https, quitarlo
                    if not video_url.startswith(('http://', 'https://')):
                        parts = video_url.split(':', 1)
                        if len(parts) > 1 and parts[1].startswith(('http://', 'https://')):
                            video_url = parts[1]
                            print(f"⚠️ URL limpiada de prefijo: {video_url}")
                
                # Si solo tenemos un ID, construir la URL
                if video_url and not video_url.startswith('http'):
                    video_url = f"https://www.youtube.com/watch?v={video_url}"
                    print(f"🔗 URL construida: {video_url}")
                
                if video_url:
                    print(f"📹 Video encontrado, extrayendo audio...")
                    # Usar la función obtener_audio_youtube para obtener el stream
                    return obtener_audio_youtube(video_url)
            
            print("❌ No se encontraron resultados")
            return None, None
            
    except Exception as e:
        print(f"❌ Error buscando en YouTube: {e}")
        import traceback
        traceback.print_exc()
        return None, None

def convertir_spotify_a_youtube(spotify_url):
    """Convierte una URL de Spotify en búsqueda de YouTube."""
    if not sp:
        return None, None
    
    try:
        track = sp.track(spotify_url)
        artist = track["artists"][0]["name"]
        title = track["name"]
        query = f"{artist} {title}"
        return buscar_en_youtube(query)
    except Exception as e:
        print(f"Error convirtiendo Spotify: {e}")
        return None, None

# -------------------------------------------------------------
# 🚀 EVENTOS DEL BOT
# -------------------------------------------------------------
@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    await bot.change_presence(activity=discord.Game("🎶 Reproduce música con !play"))

# -------------------------------------------------------------
# 🎵 COMANDOS DE MÚSICA
# -------------------------------------------------------------

@bot.command()
async def play(ctx, *, url):
    """Reproduce una canción desde YouTube o Spotify."""
    if not ctx.author.voice:
        await ctx.send("❌ Debes estar en un canal de voz.")
        return

    channel = ctx.author.voice.channel
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if not vc:
        try:
            vc = await channel.connect()
        except Exception as e:
            await ctx.send(f"❌ Error conectando al canal de voz: {str(e)}")
            return

    try:
        # Detectar fuente (Spotify o YouTube)
        if "spotify.com" in url:
            if not sp:
                await ctx.send("❌ Soporte de Spotify no disponible. Configura las credenciales en .env")
                return
                
            await ctx.send("🎧 Procesando enlace de Spotify...")
            stream_url, title = convertir_spotify_a_youtube(url)
            
            if not stream_url:
                await ctx.send("❌ Error al obtener la canción desde Spotify.")
                return
                
            await ctx.send(f"🎵 Reproduciendo desde Spotify → **{title}**")
            
        elif "youtube.com" in url or "youtu.be" in url:
            stream_url, title = obtener_audio_youtube(url)
            
            if not stream_url:
                await ctx.send("❌ No se pudo obtener el audio de YouTube")
                return
                    
            await ctx.send(f"🎶 Reproduciendo desde YouTube → **{title}**")
            
        else:
            # Buscar por nombre en YouTube
            await ctx.send(f"🔍 Buscando: **{url}**...")
            stream_url, title = buscar_en_youtube(url)
            
            if not stream_url:
                await ctx.send("❌ No se encontraron resultados.")
                return
                
            await ctx.send(f"🎶 Reproduciendo → **{title}**")

        # Si ya hay música sonando, la detiene antes de reproducir la nueva
        if vc.is_playing():
            vc.stop()

        # Reproducir el audio
        try:
            # Usar FFmpegPCMAudio con ruta explícita y opciones de alta calidad
            ffmpeg_options = {
                'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
                'options': '-vn -ar 48000 -ac 2 -b:a 192k -bufsize 512k'
            }
            source = discord.FFmpegPCMAudio(
                stream_url, 
                executable=FFMPEG_PATH,
                **ffmpeg_options
            )
            vc.play(source, after=lambda e: print(f'❌ Error en reproducción: {e}') if e else print('✅ Reproducción finalizada'))
        except Exception as audio_error:
            await ctx.send(f"❌ Error reproduciendo audio: {str(audio_error)}")
            print(f"Error de audio: {audio_error}")
        
    except Exception as e:
        await ctx.send(f"❌ Error inesperado: {str(e)}")
        print(f"Error en comando play: {e}")

@bot.command()
async def stop(ctx):
    """Detiene la música actual."""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc and vc.is_playing():
        vc.stop()
        await ctx.send("⏹️ Música detenida.")

@bot.command(aliases=['disconnect', 'dc'])
async def leave(ctx):
    """Desconecta el bot del canal de voz."""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc:
        await vc.disconnect()
        await ctx.send("👋 Bot desconectado del canal de voz.")
    else:
        await ctx.send("❌ El bot no está conectado a ningún canal de voz.")

@bot.command()
async def pause(ctx):
    """Pausa la música actual."""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc and vc.is_playing():
        vc.pause()
        await ctx.send("⏸️ Música pausada.")
    else:
        await ctx.send("❌ No hay música reproduciéndose.")

@bot.command()
async def resume(ctx):
    """Reanuda la música pausada."""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc and vc.is_paused():
        vc.resume()
        await ctx.send("▶️ Música reanudada.")
    else:
        await ctx.send("❌ No hay música pausada.")

@bot.command()
async def ping(ctx):
    """Verifica la latencia del bot."""
    latency = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! Latencia: {latency}ms")

@bot.command()
async def comandos(ctx):
    """Muestra todos los comandos disponibles."""
    embed = discord.Embed(
        title="🎵 ZenithMusic - Comandos",
        description="Bot de música para Discord",
        color=0x1DB954
    )
    
    embed.add_field(
        name="🎶 Reproducción",
        value=(
            "`!play <url/búsqueda>` - Reproduce música desde YouTube/Spotify\n"
            "`!stop` - Detiene la música\n"
            "`!pause` - Pausa la música\n"
            "`!resume` - Reanuda la música"
        ),
        inline=False
    )
    
    embed.add_field(
        name="🔧 Control",
        value=(
            "`!leave` - Desconecta el bot\n"
            "`!ping` - Verifica latencia\n"
            "`!comandos` - Muestra esta ayuda"
        ),
        inline=False
    )
    
    embed.add_field(
        name="🎯 Fuentes soportadas",
        value="• YouTube (URLs y búsquedas)\n• Spotify (URLs)",
        inline=False
    )
    
    embed.set_footer(text="ZenithMusic | Desarrollado por TheYa")
    
    await ctx.send(embed=embed)

# -------------------------------------------------------------
# 🟢 EJECUTAR EL BOT
# -------------------------------------------------------------
print("\n🚀 Iniciando ZenithMusic...")
print("📁 Cargando configuración desde .env...")

try:
    bot.run(DISCORD_TOKEN)
except Exception as e:
    print(f"\n❌ Error iniciando el bot: {e}")
    print("Verifica que:")
    print("  1. El token en .env sea correcto")
    print("  2. El bot tenga los permisos necesarios")
    print("  3. FFmpeg esté instalado en tu sistema")
