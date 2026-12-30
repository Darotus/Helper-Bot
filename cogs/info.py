import discord
from discord.ext import commands

class Info(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    @commands.guild_only()
    async def server(self, ctx):
        guild = ctx.guild
        embed = discord.Embed(
            title=f"• **Сервер** {guild.name}",
            description=(
                f"**Владелец:** <@{guild.owner_id}>\n"
                f"**Участников:** {guild.member_count}\n"
                f"**Каналов:** {len(guild.channels)}\n"
                f"**Ролей:** {len(guild.roles) - 1}\n"
                f"**Создан:** {guild.created_at:%d.%m.%Y}"
            ),
            color=discord.Color.blurple(),
        )
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        embed.set_footer(text=f"ID: {guild.id}")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Info(bot))
