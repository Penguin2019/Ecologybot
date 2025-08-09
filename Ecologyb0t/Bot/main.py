import discord
from discord.ext import commands
import os 

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'Ha iniciado sesión como {bot.user}')

@bot.command()
async def Hola(ctx):
    await ctx.send("Hola :D")
    await ctx.send("Te tengo unas ideas de algunas manualidades interesantes con materiales reciclados, escribe la opcion que te interese.")
    await ctx.send("papel")
    await ctx.send("plastico")
    cat = "cat.jpg"
    image_path = f'imagenes/{cat}'
    with open(image_path, 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)
        
@bot.command()
async def Papel(ctx):
    await ctx.send("¡Genial! Aquì tienes algunas ideas para manualidades con papel reciclado, escoge la que màs te interese")
    await ctx.send("Flores decorativas")
    await ctx.send("Canastas")
    
@bot.command()
async def Flores(ctx):
    await ctx.send("¡Genial! Vamos a crear unas hermosas flores")
    await ctx.send("Materiales: Papel reciclado, tijeras , pegamento, lápices o pinturas (opcional), un palito o limpiapipas para el tallo")
    await ctx.send("Pasos: Recorta varios círculos o pétalos del papel reciclado, luego pinta o decora los pétalos si quieres, posteriormente pega los pétalos uno encima del otro formando una flor, por ultimo pega la flor al palito o limpiapipas para hacer el tallo.")
    await ctx.send("Felicidades ya tienes tus flores")
    flores = "flores.jpg"
    image_path = f'imagenes/{flores}'
    with open(image_path, 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)
@bot.command()
async def Canasta(ctx):
    await ctx.send("¡Genial! Vamos a crear una linda canasta")
    await ctx.send("Materiales: Papel reciclado, tijeras , pegamento, pinturas, regla y lapiz")
    await ctx.send("Pasos: Primero cortas varias tiras de 3x30cm, luego corta tiras para hacer la base teje 5 tiras horizontales y 5 verticales como un tapete entrelazadoluego levanta los lados, dobla las puntas hacia arriba y teje más tiras alrededor para formar las paredes. Pega todo y pega una tira como asa arriba")
    canasta = "canasta.jpg"
    image_path = f'imagenes/{canasta}'
    with open(image_path, 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)
@bot.command()
async def Plastico (ctx):
    await ctx.send("Por ahora no tenemos datos :c")

    Sadhamster = "Sadhamster.jpg"
    image_path = f'imagenes/{Sadhamster}'
    with open(image_path, 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)

bot.run("MTQwMzUzMDMxNzE0MjQyOTY5Ng.GKbBQN.qcFLVoy6vVOSOXR_wdgiwnoBgINIcyytWi95UE")