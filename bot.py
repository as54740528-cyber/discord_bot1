import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 욕 리스트
bad_words = ["시발", "병신", "ㅅㅂ", "개새끼", "븅신"]

# 봇 실행
@bot.event
async def on_ready():
    print(f"봇 실행됨: {bot.user}")

# 욕 감지
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    for word in bad_words:
        if word in message.content:
            await message.channel.send(f"{message.author.mention} 욕하지 마! 😡")
            break

    await bot.process_commands(message)

# 입장 메시지
@bot.event
async def on_member_join(member):
    channel = member.guild.system_channel

    if channel:
        await channel.send(f"{member.mention} 환영해!! 🎉")

# 기본 명령어
@bot.command()
async def 안녕(ctx):
    await ctx.send("안녕! 👋")

@bot.command()
async def 테스트(ctx):
    await ctx.send("정상 작동 중! ✅")

@bot.command()
async def 핑(ctx):
    await ctx.send("퐁! 🏓")

@bot.command()
async def 뭐해(ctx):
    await ctx.send("너랑 놀고 있어 😎")

@bot.command()
async def 사랑해(ctx):
    await ctx.send("나도 😎")

@bot.command()
async def 심심해(ctx):
    await ctx.send("나랑 놀자 😆")

@bot.command()
async def 웃어(ctx):
    await ctx.send("ㅋㅋㅋㅋㅋㅋ")

# 랜덤 기능
@bot.command()
async def 주사위(ctx):
    await ctx.send(f"🎲 {random.randint(1,6)} 나왔어!")

@bot.command()
async def 랜덤(ctx):
    await ctx.send(f"숫자: {random.randint(1,100)}")

@bot.command()
async def 운세(ctx):
    luck = ["대박!", "좋음!", "보통!", "망함 😭"]
    await ctx.send(random.choice(luck))

@bot.command()
async def 동전(ctx):
    result = random.choice(["앞면", "뒷면"])
    await ctx.send(f"🪙 {result}")

# 게임 기능
@bot.command()
async def 가위바위보(ctx, user_choice):
    choices = ["가위", "바위", "보"]
    bot_choice = random.choice(choices)

    if user_choice not in choices:
        await ctx.send("가위 / 바위 / 보 중 하나만 입력!")
        return

    if user_choice == bot_choice:
        result = "비겼다!"
    elif (
        (user_choice == "가위" and bot_choice == "보") or
        (user_choice == "바위" and bot_choice == "가위") or
        (user_choice == "보" and bot_choice == "바위")
    ):
        result = "네가 이겼다! 🎉"
    else:
        result = "내가 이겼다 😎"

    await ctx.send(f"너: {user_choice}\n나: {bot_choice}\n{result}")

# 관리자 기능
@bot.command()
@commands.has_permissions(manage_messages=True)
async def 청소(ctx, amount: int):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"{amount}개 메시지 삭제 완료! 🧹", delete_after=3)

# 서버 정보
@bot.command()
async def 서버정보(ctx):
    guild = ctx.guild
    await ctx.send(
        f"서버 이름: {guild.name}\n"
        f"멤버 수: {guild.member_count}"
    )

# 프로필 보기
@bot.command()
async def 프로필(ctx, member: discord.Member = None):
    if member is None:
        member = ctx.author

    await ctx.send(
        f"이름: {member.name}\n"
        f"ID: {member.id}"
    )

bot.run("TOKEN")