import os
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TOKEN")

async def tiktok(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if "tiktok.com" not in url:
        await update.message.reply_text("❌ Kirim link TikTok yang valid")
        return

    await update.message.reply_text("⏳ Download video...")

    ydl_opts = {
        'outtmpl': 'video.mp4',
        'format': 'mp4',
        'merge_output_format': 'mp4',
        'quiet': True,
        'noplaylist': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        await update.message.reply_video(video=open("video.mp4", "rb"))
        os.remove("video.mp4")

    except Exception:
        await update.message.reply_text("❌ Gagal download video")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, tiktok))

print("🤖 Bot TikTok aktif...")
app.run_polling()
