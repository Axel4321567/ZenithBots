import discord
from discord.ext import commands
import os
import asyncio
import yt_dlp
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import ffmpeg
from dotenv import load_dotenv
import logging

# Cargar variables de entorno
load_dotenv(dotenv_path='../../../.env')

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MusicBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.voice_states = True
        
        super().__init__(
            command_prefix='!',
            intents=intents,
            description='Bot de música para Discord con soporte para YouTube y Spotify'
        )
        
        # Configurar Spotify
        self.spotify = None
        self.setup_spotify()
        
        # Configurar yt-dlp
        self.ytdl_format_options = {
            'format': 'bestaudio/best',
            'outtmpl': '%(extractor)s-%(id)s-%(title)s.%(ext)s',
            'restrictfilenames': True,
            'noplaylist': True,
            'nocheckcertificate': True,
            'ignoreerrors': False,
            'logtostderr': False,
            'quiet': True,
            'no_warnings': True,
            'default_search': 'auto',
            'source_address': '0.0.0.0'
        }
        
        self.ffmpeg_options = {
            'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
            'options': '-vn'
        }
        
        self.ytdl = yt_dlp.YoutubeDL(self.ytdl_format_options)
        
        # Queue de música
        self.queue = {}
        self.voice_clients = {}

    def setup_spotify(self):
        """Configurar cliente de Spotify"""
        try:
            client_id = os.getenv('SPOTIFY_CLIENT_ID')
            client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
            
            if client_id and client_secret:
                self.spotify = spotipy.Spotify(
                    client_credentials_manager=SpotifyClientCredentials(
                        client_id=client_id,
                        client_secret=client_secret
                    )
                )
                logger.info("Spotify configurado exitosamente")
            else:
                logger.warning("Credenciales de Spotify no encontradas")
        except Exception as e:
            logger.error(f"Error configurando Spotify: {e}")

    async def on_ready(self):
        """Evento cuando el bot está listo"""
        logger.info(f'{self.user} se ha conectado a Discord!')
        logger.info(f'Conectado a {len(self.guilds)} servidores')
        
        # Establecer actividad
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.listening,
                name="música | !help"
            )
        )

    async def extract_info(self, url, download=False):
        """Extraer información de un video"""
        loop = asyncio.get_event_loop()
        data = await loop.run_in_executor(
            None, 
            lambda: self.ytdl.extract_info(url, download=download)
        )
        return data

    async def play_next(self, guild_id):
        """Reproducir siguiente canción en la queue"""
        if guild_id in self.queue and self.queue[guild_id]:
            url, title = self.queue[guild_id].pop(0)
            
            try:
                source = discord.FFmpegPCMAudio(url, **self.ffmpeg_options)
                
                if guild_id in self.voice_clients:
                    self.voice_clients[guild_id].play(
                        source,
                        after=lambda e: asyncio.create_task(self.play_next(guild_id)) if e else None
                    )
                    logger.info(f"Reproduciendo: {title}")
            except Exception as e:
                logger.error(f"Error reproduciendo audio: {e}")
                await self.play_next(guild_id)

    async def search_spotify(self, query):
        """Buscar en Spotify"""
        if not self.spotify:
            return None
            
        try:
            results = self.spotify.search(q=query, type='track', limit=1)
            if results['tracks']['items']:
                track = results['tracks']['items'][0]
                return f"{track['artists'][0]['name']} - {track['name']}"
        except Exception as e:
            logger.error(f"Error buscando en Spotify: {e}")
        return None

# Comandos del bot
@commands.command(name='play', aliases=['p'])
async def play(ctx, *, query):
    """Reproducir música desde YouTube o Spotify"""
    if not ctx.author.voice:
        await ctx.send("❌ Debes estar en un canal de voz para usar este comando.")
        return

    # Conectar al canal de voz
    if ctx.guild.id not in ctx.bot.voice_clients:
        channel = ctx.author.voice.channel
        voice_client = await channel.connect()
        ctx.bot.voice_clients[ctx.guild.id] = voice_client
    
    # Buscar en Spotify si es una URL de Spotify
    if 'spotify.com' in query:
        spotify_query = await ctx.bot.search_spotify(query)
        if spotify_query:
            query = spotify_query
    
    try:
        # Extraer información del video
        data = await ctx.bot.extract_info(query, download=False)
        
        if 'entries' in data:
            # Es una playlist
            data = data['entries'][0]
        
        url = data.get('url')
        title = data.get('title', 'Título desconocido')
        
        # Añadir a la queue
        if ctx.guild.id not in ctx.bot.queue:
            ctx.bot.queue[ctx.guild.id] = []
        
        ctx.bot.queue[ctx.guild.id].append((url, title))
        
        # Si no está reproduciendo, empezar
        if not ctx.bot.voice_clients[ctx.guild.id].is_playing():
            await ctx.bot.play_next(ctx.guild.id)
            await ctx.send(f"🎵 Reproduciendo: **{title}**")
        else:
            await ctx.send(f"📝 Añadido a la queue: **{title}**")
            
    except Exception as e:
        await ctx.send(f"❌ Error: {str(e)}")

@commands.command(name='stop')
async def stop(ctx):
    """Detener la música y desconectar"""
    if ctx.guild.id in ctx.bot.voice_clients:
        await ctx.bot.voice_clients[ctx.guild.id].disconnect()
        del ctx.bot.voice_clients[ctx.guild.id]
        
        if ctx.guild.id in ctx.bot.queue:
            ctx.bot.queue[ctx.guild.id].clear()
            
        await ctx.send("⏹️ Música detenida y desconectado del canal de voz.")

@commands.command(name='pause')
async def pause(ctx):
    """Pausar la música"""
    if ctx.guild.id in ctx.bot.voice_clients:
        ctx.bot.voice_clients[ctx.guild.id].pause()
        await ctx.send("⏸️ Música pausada.")

@commands.command(name='resume')
async def resume(ctx):
    """Reanudar la música"""
    if ctx.guild.id in ctx.bot.voice_clients:
        ctx.bot.voice_clients[ctx.guild.id].resume()
        await ctx.send("▶️ Música reanudada.")

@commands.command(name='skip')
async def skip(ctx):
    """Saltar a la siguiente canción"""
    if ctx.guild.id in ctx.bot.voice_clients:
        ctx.bot.voice_clients[ctx.guild.id].stop()
        await ctx.send("⏭️ Canción saltada.")

@commands.command(name='queue', aliases=['q'])
async def queue(ctx):
    """Mostrar la queue actual"""
    if ctx.guild.id not in ctx.bot.queue or not ctx.bot.queue[ctx.guild.id]:
        await ctx.send("📝 La queue está vacía.")
        return
    
    queue_list = []
    for i, (url, title) in enumerate(ctx.bot.queue[ctx.guild.id][:10], 1):
        queue_list.append(f"{i}. {title}")
    
    embed = discord.Embed(
        title="🎵 Queue de Música",
        description="\n".join(queue_list),
        color=0x1DB954
    )
    
    if len(ctx.bot.queue[ctx.guild.id]) > 10:
        embed.set_footer(text=f"Y {len(ctx.bot.queue[ctx.guild.id]) - 10} más...")
    
    await ctx.send(embed=embed)

# Añadir comandos al bot
def setup_commands(bot):
    bot.add_command(play)
    bot.add_command(stop)
    bot.add_command(pause)
    bot.add_command(resume)
    bot.add_command(skip)
    bot.add_command(queue)

# Función principal
async def main():
    bot = MusicBot()
    setup_commands(bot)
    
    token = os.getenv('MUSIC_BOT_TOKEN')
    if not token:
        logger.error("Token del bot no encontrado. Verifica tu archivo .env")
        return
    
    try:
        await bot.start(token)
    except KeyboardInterrupt:
        logger.info("Bot detenido por el usuario")
    except Exception as e:
        logger.error(f"Error iniciando el bot: {e}")

if __name__ == "__main__":
    asyncio.run(main())