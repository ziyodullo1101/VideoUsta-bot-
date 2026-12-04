import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
TOKEN = os.environ.get(9035203099:AAEXZ0HMq4Z8SFe3HA2gtvLCd0ZiDmhcYHg)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Assalomu alaykum! 🎬\n\nMen VideoUsta Pro botman.\n\nMenga matn yuboring, men ssenariy tayyorlab beraman.")
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"🎬 SSENARIY:\n\nMavzu: {text}\n\n1. Salomlashish (0-5 sek)\nAssalomu alaykum, bugun {text} haqida gaplashamiz.\n\n2. Asosiy qism (5-40 sek)\n3 ta muhim maslahat...\n\n3. Yakun (40-60 sek)\nObuna bo'lishni unutmang!")
if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.run_polling()
