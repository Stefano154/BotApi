import discord, os
from discord.ext import commands
from dotenv import load_dotenv
import api


load_dotenv()
token = os.getenv("dt")

# Inicializar el bot
intents = discord.Intents.default()
intents.message_content = True  # Para leer mensajes
bot = commands.Bot(command_prefix="!", intents=intents)

# Manejador de comando !start
@bot.command()
async def start(ctx):
    await ctx.send("¡Hola! Soy un bot que anuncia el pronóstico del tiempo y da datos curiosos.")

@bot.command(name='clima')
async def clima(ctx, ciudad: str):
    info_clima = api.consultar_clima(ciudad)
    if info_clima:
        await ctx.send(f"El clima en {ciudad} es: {info_clima}")
        api.speak(info_clima)
    else:
        await ctx.send("No se pudo obtener el clima. Por favor, inténtalo de nuevo más tarde.")
        api.speak("No se pudo obtener el clima.")

@bot.command(name='fact')
async def fact(ctx):
    dato = api.obtener_dato_curioso()
    await ctx.send(f"💡 Dato curioso: {dato}")
    api.speak(dato)

# Iniciar el bot
bot.run(token)