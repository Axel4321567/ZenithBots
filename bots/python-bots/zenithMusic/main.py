import discord
from discord.ext import commands
import yt_dlp
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import asyncio
import os
from dotenv import load_dotenv
import logging

# Cargar variables de entorno
load_dotenv(dotenv_path='../../../.env')

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ZenithMusicBot(commands.Bot):
    def __init__(self):
        # Configurar intents
        intents = discord.Intents.default()
        intents.message_content = True
        intents.voice_states = True
        
        super().__init__(
            command_prefix="!",
            intents=intents,
            description='ZenithMusic - Bot de música para Discord'
        )
        
        # Configurar Spotify
        self.spotify = None
        self.setup_spotify()
        
        # Configuración de yt-dlp
        self.ydl_opts = {
            "format": "bestaudio/best",
            "quiet": True,
            "no_warnings": True,
            'extractaudio': True,
            'audioformat': 'opus',
            'outtmpl': '%(extractor)s-%(id)s-%(title)s.%(ext)s',
            'restrictfilenames': True,
            'noplaylist': True,
            'nocheckcertificate': True,
            'ignoreerrors': False,
            'logtostderr': False,
            'default_search': 'auto',
            'source_address': '0.0.0.0'
        }
        
        # Opciones de FFmpeg
        self.ffmpeg_options = {
            'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
            'options': '-vn'
        }

    def setup_spotify(self):
        """Configurar cliente de Spotify"""
        try:
            client_id = os.getenv('SPOTIFY_CLIENT_ID')
            client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
            
            if client_id and client_secret:
                self.spotify = spotipy.Spotify(
                    auth_manager=SpotifyClientCredentials(
                        client_id=client_id,
                        client_secret=client_secret
                    )
                )
                logger.info("✅ Spotify configurado exitosamente")
            else:
                logger.warning("⚠️ Credenciales de Spotify no encontradas en .env")
        except Exception as e:
            logger.error(f"❌ Error configurando Spotify: {e}")

    async def on_ready(self):
        """Evento cuando el bot está listo"""
        logger.info(f"✅ {self.user} se ha conectado a Discord!")
        logger.info(f"🎵 ZenithMusic conectado a {len(self.guilds)} servidores")
        
        # Establecer actividad
        await self.change_presence(
            activity=discord.Game("🎶 Reproduce música con !play")
        )

    def buscar_en_youtube(self, query):
        """Busca una canción por nombre y devuelve el audio URL y título."""
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(f"ytsearch:{query}", download=False)
                if info and 'entries' and info['entries']:
                    entry = info['entries'][0]
                    return entry.get("url"), entry.get("title", "Título desconocido")
                else:
                    return None, None
        except Exception as e:
            logger.error(f"Error buscando en YouTube: {e}")
            return None, None

    def convertir_spotify_a_youtube(self, spotify_url):
        """Convierte una URL de Spotify en búsqueda de YouTube."""
        if not self.spotify:
            return None, None
            
        try:
            track = self.spotify.track(spotify_url)
            artist = track["artists"][0]["name"]
            title = track["name"]
            query = f"{artist} {title}"
            return self.buscar_en_youtube(query)
        except Exception as e:
            logger.error(f"Error convirtiendo Spotify: {e}")
            return None, None

    async def extract_info(self, url):
        """Extrae información de una URL de YouTube"""
        try:
            loop = asyncio.get_event_loop()
            data = await loop.run_in_executor(
                None,
                lambda: yt_dlp.YoutubeDL(self.ydl_opts).extract_info(url, download=False)
            )
            return data
        except Exception as e:
            logger.error(f"Error extrayendo info: {e}")
            return None

# Crear instancia del bot
bot = ZenithMusicBot()

# -------------------------------------------------------------
# 🎵 COMANDOS DE MÚSICA
# -------------------------------------------------------------

@bot.command(name='play', aliases=['p'])
async def play(ctx, *, url):
    """Reproduce una canción desde YouTube o Spotify."""
    if not ctx.author.voice:
        await ctx.send("❌ Debes estar en un canal de voz.")
        return

    channel = ctx.author.voice.channel
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    
    # Conectar al canal de voz si no está conectado
    if not vc:
        try:
            vc = await channel.connect()
        except Exception as e:
            await ctx.send(f"❌ Error conectando al canal de voz: {str(e)}")
            return

    try:
        # Detectar fuente (Spotify o YouTube)
        if "spotify.com" in url:
            await ctx.send("🎧 Procesando enlace de Spotify...")
            stream_url, title = bot.convertir_spotify_a_youtube(url)
            
            if not stream_url:
                await ctx.send("❌ Error al obtener la canción desde Spotify.")
                return
                
            await ctx.send(f"🎵 Reproduciendo desde Spotify → **{title}**")
            
        elif "youtube.com" in url or "youtu.be" in url:
            await ctx.send("🔍 Procesando enlace de YouTube...")
            data = await bot.extract_info(url)
            
            if not data:
                await ctx.send("❌ Error al procesar el enlace de YouTube.")
                return
                
            stream_url = data.get("url")
            title = data.get("title", "Título desconocido")
            await ctx.send(f"🎶 Reproduciendo desde YouTube → **{title}**")
            
        else:
            # Buscar por nombre en YouTube
            await ctx.send(f"🔍 Buscando: **{url}**...")
            stream_url, title = bot.buscar_en_youtube(url)
            
            if not stream_url:
                await ctx.send("❌ No se encontraron resultados.")
                return
                
            await ctx.send(f"🎶 Reproduciendo → **{title}**")

        # Si ya hay música sonando, la detiene antes de reproducir la nueva
        if vc.is_playing():
            vc.stop()

        # Reproducir el audio
        try:
            source = discord.FFmpegPCMAudio(stream_url, **bot.ffmpeg_options)
            vc.play(source)
            
        except Exception as e:
            await ctx.send(f"❌ Error reproduciendo audio: {str(e)}")
            
    except Exception as e:
        await ctx.send(f"❌ Error inesperado: {str(e)}")
        logger.error(f"Error en comando play: {e}")

@bot.command()
async def stop(ctx):
    """Detiene la música actual."""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc and vc.is_playing():
        vc.stop()
        await ctx.send("⏹️ Música detenida.")
    else:
        await ctx.send("❌ No hay música reproduciéndose.")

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
async def ping(ctx):
    """Verifica la latencia del bot."""
    latency = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! Latencia: {latency}ms")

@bot.command()
async def help_music(ctx):
    """Muestra la ayuda de comandos de música."""
    embed = discord.Embed(
        title="🎵 ZenithMusic - Comandos",
        description="Bot de música para Discord",
        color=0x1DB954
    )
    
    embed.add_field(
        name="🎶 Reproducción",
        value="`!play <url/búsqueda>` - Reproduce música\n"
              "`!stop` - Detiene la música\n"
              "`!pause` - Pausa la música\n"
              "`!resume` - Reanuda la música",
        inline=False
    )
    
    embed.add_field(
        name="🔧 Control",
        value="`!leave` - Desconecta el bot\n"
              "`!ping` - Verifica latencia",
        inline=False
    )
    
    embed.add_field(
        name="🎯 Fuentes soportadas",
        value="• YouTube (URLs y búsquedas)\n"
              "• Spotify (URLs)\n"
              "• Búsquedas por texto",
        inline=False
    )
    
    embed.set_footer(text="ZenithMusic v2.0 | Desarrollado para ZenithBots")
    
    await ctx.send(embed=embed)

# -------------------------------------------------------------
# 🟢 FUNCIÓN PRINCIPAL
# -------------------------------------------------------------
async def main():
    # Obtener token desde variables de entorno
    token = os.getenv('ZENITH_MUSIC_BOT_TOKEN')
    
    if not token:
        logger.error("❌ Token del bot no encontrado. Verifica tu archivo .env")
        logger.error("Añade: ZENITH_MUSIC_BOT_TOKEN=tu_token_aqui")
        return
    
    try:
        await bot.start(token)
    except KeyboardInterrupt:
        logger.info("🛑 Bot detenido por el usuario")
    except Exception as e:
        logger.error(f"❌ Error iniciando el bot: {e}")

if __name__ == "__main__":
    asyncio.run(main())