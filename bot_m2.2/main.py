import discord
import os
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.command()
async def exconta(ctx):
    for i in range(len(os.listdir('images2'))):
        ima = os.listdir('images2')[i]
        with open(f'images2/{ima}', 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)
    await ctx.send(f'Si ya tienes claro explicado escribe $triconta para empesar la trivia')

@bot.command()
async def triconta(ctx):
    imat = random.choice(os.listdir('images'))
    with open(f'images/{imat}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)
    await ctx.send(f'Escribe $res para saber la respuesta.')

@bot.command()
async def res(ctx):
    imat = random.choice(os.listdir('images'))
    await ctx.send(f'Segun la imagen que te salio revisa con exconta para saber si lo hiciste bien.')
    
bot.run("MTU3NzQ3MjA2TkzNA.GLjd1v.2xn40uivUIGb3lGBj9vjkdl19sumtj961dmNjc")