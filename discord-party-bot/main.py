import discord
from discord.ext import commands
import os

# ===== LOAD ENV =====
TOKEN = os.getenv("TOKEN")
CATEGORY_ID = os.getenv("CATEGORY_ID")

# Nếu chưa có ENV cho CATEGORY thì đọc từ file
if CATEGORY_ID is None:
    if os.path.exists("category.txt"):
        with open("category.txt", "r") as f:
            CATEGORY_ID = f.read().strip()
    else:
        CATEGORY_ID = "0"   # Tránh lỗi

CATEGORY_ID = int(CATEGORY_ID)

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


# ===== LỆNH ĐỔI CATEGORY =====
@bot.command()
@commands.has_permissions(administrator=True)
async def setcategory(ctx, new_id: int):
    global CATEGORY_ID

    CATEGORY_ID = new_id

    # Lưu vào file để lần sau bot đọc
    with open("category.txt", "w") as f:
        f.write(str(new_id))

    await ctx.reply(f"✔ Đã đổi CATEGORY ID thành **{new_id}**")


# ===== LỆNH START PARTY =====
@bot.command()
async def start(ctx):
    category = ctx.guild.get_channel(CATEGORY_ID)

    if category is None:
        return await ctx.reply("❌ CATEGORY không tồn tại!")

    overwrites = {
        ctx.guild.default_role: discord.PermissionOverwrite(read_messages=False),
        ctx.author: discord.PermissionOverwrite(read_messages=True)
    }

    channel = await category.create_text_channel(f"party-{ctx.author.name}", overwrites=overwrites)

    await ctx.reply(f"🎉 Party created: {channel.mention}")


# ===== LỆNH END PARTY =====
@bot.command()
async def end(ctx):
    channel = ctx.channel
    if "party" in channel.name:
        await channel.delete()
    else:
        await ctx.reply("❌ Lệnh này chỉ dùng trong party channel!")


bot.run(TOKEN)
