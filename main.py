import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents, help_command=None)

@bot.event
async def setup_hook():
    await bot.load_extension("cogs.info")

@bot.event
async def on_ready():
    print("=" * 40)
    print("Бот запущен")
    print(f"Имя: {bot.user}")
    print(f"ID: {bot.user.id}")
    print(f"Создан: {bot.user.created_at:%d.%m.%Y}")
    print(f"Версия discord.py: {discord.__version__}")
    print(f"Пинг: {round(bot.latency * 1000)} мс")
    print(f"Префикс: {bot.command_prefix}")
    print(f"Команды: {', '.join(c.name for c in bot.commands)}")
    print(f"Серверов: {len(bot.guilds)}")
    for guild in bot.guilds:
        print(f"  - {guild.name} (ID: {guild.id}), участников: {guild.member_count}")
    print("=" * 40)

if __name__ == "__main__":
    bot.run(TOKEN)
