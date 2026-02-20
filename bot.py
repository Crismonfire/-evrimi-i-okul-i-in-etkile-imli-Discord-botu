import discord
from discord.ext import commands

# ⚠️ BURAYA YENİ TOKENİNİ YAZ
TOKEN = "Token"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 📚 Global Ders Programı
lesson_schedule = """
📚 **Haftalık Ders Programı**

🗓 Pazartesi
- 10:00 Matematik
- 12:00 Fizik

🗓 Salı
- 11:00 Kimya
- 14:00 İngilizce

🗓 Çarşamba
- 10:00 Biyoloji
- 13:00 Tarih

🗓 Perşembe
- 09:00 Coğrafya
- 12:00 Matematik

🗓 Cuma
- 10:00 Fizik
- 13:00 İngilizce
"""

# 🎓 Buton View (Persistent)
class ScheduleView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)  # ✅ Persistent için şart

    @discord.ui.button(
        label="📚 Ders Programını Al",
        style=discord.ButtonStyle.green,
        custom_id="schedule_button"  # ✅ ZORUNLU
    )
    async def send_schedule(self, interaction: discord.Interaction, button: discord.ui.Button):
        try:
            await interaction.user.send(lesson_schedule)
            await interaction.response.send_message(
                "📩 Ders programı DM olarak gönderildi!",
                ephemeral=True
            )
        except discord.Forbidden:
            await interaction.response.send_message(
                "❌ Sana DM gönderemiyorum. DM'lerini açmalısın.",
                ephemeral=True
            )

# 🚀 Bot hazır olduğunda
@bot.event
async def on_ready():
    bot.add_view(ScheduleView())  # Persistent view ekleme
    print(f"{bot.user} aktif!")

# 📌 Program mesajını kanala gönderme (Admin)
@bot.command()
@commands.has_permissions(administrator=True)
async def program(ctx):
    embed = discord.Embed(
        title="🎓 Çevrimiçi Okul Ders Programı",
        description="Ders programını almak için aşağıdaki butona tıkla 👇",
        color=discord.Color.blue()
    )
    await ctx.send(embed=embed, view=ScheduleView())

# 🛠️ Ders Programını Güncelleme (Admin)
@bot.command()
@commands.has_permissions(administrator=True)
async def program_guncelle(ctx, *, yeni_program):
    global lesson_schedule
    lesson_schedule = yeni_program
    await ctx.send("✅ Ders programı başarıyla güncellendi!")

# ❌ Yetki Hatası
@program.error
async def program_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Bu komutu sadece adminler kullanabilir!")

bot.run(TOKEN)