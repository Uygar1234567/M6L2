import discord 
from discord.ext import commands
from config import TOKEN
from logic import foto_cevir, foto_uret
intents=discord.Intents.all()
bot=commands.Bot(command_prefix="!", intents=intents)
@bot.event
async def on_ready():
    print(f"{bot.user} olarak giris yapti")
@bot.command()
async def selam(ctx):
    await ctx.send(f"Selam {ctx.author} ben {bot.user}'im")

@bot.command()
async def image_gen(ctx, *, prompt: str=""):
    if prompt:
        message=await ctx.send(f"Generating img, pls wait (for a min or 2)")    
        try:
            THXM=foto_uret(prompt)
            foto_cevir(THXM, "output.jpg")
            await message.edit(content="image is generated")
            with open("output.jpg", "rb") as f:
                picture=discord.File(f)
                await ctx.send(file=picture)
        except Exception as a:
            await ctx.send(a)
    else:
        await ctx.send("prompt girin")
bot.run(TOKEN)