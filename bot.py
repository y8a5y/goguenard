import os, dotenv, discord
from discord import option, ApplicationContext as Context
from subprocess import run, PIPE

bot = discord.Bot()

@bot.slash_command(
    name="daily-seed",
    description="Prints the Balatro seed of the day (seed reset at midnight)",
)
async def seed(ctx: Context):
    generator = run("date -I | sha1sum - | cut -c1-8 | tr a-z A-Z | tr 0 O", stdout=PIPE, stderr=None, shell=True)
    seed = generator.stdout.decode().strip()

    await ctx.respond(f"the seed of the day is `{seed}`")

@bot.event
async def on_ready():
    print(f"logged in as {bot.user}")

dotenv.load_dotenv()
bot.run(os.getenv("DISCORD_TOKEN"))
