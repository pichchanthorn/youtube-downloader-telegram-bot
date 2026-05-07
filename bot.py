from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

import yt_dlp
import os

BOT_TOKEN = "8567929999:AAEp73qLxj-sPPbFu-JJQQwY8hl9xrVxQ0U"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "សួស្តី 👋\n"
        "ខ្ញុំជា YouTube Downloader Bot\n\n"
        "ប្រើ Command:\n"
        "/audio YouTube_Link\n"
        "/video YouTube_Link"
    )


async def download_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text(
            "សូមផ្ញើ YouTube link"
        )
        return

    url = context.args[0]

    await update.message.reply_text("កំពុង Download Audio...")

    os.makedirs("downloads", exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": "downloads/%(title)s.%(ext)s",
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        await update.message.reply_audio(
            audio=open(filename, "rb")
        )

        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")


async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text(
            "សូមផ្ញើ YouTube link"
        )
        return

    url = context.args[0]

    await update.message.reply_text("កំពុង Download Video...")

    os.makedirs("downloads", exist_ok=True)

    ydl_opts = {
        "format": "best[ext=mp4]",
        "outtmpl": "downloads/%(title)s.%(ext)s",
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        await update.message.reply_video(
            video=open(filename, "rb")
        )

        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")


def main():

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("audio", download_audio))
    app.add_handler(CommandHandler("video", download_video))

    print("Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()