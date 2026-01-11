from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! I am your movie bot.")

app = ApplicationBuilder().token("8132555300:AAHt_b-DPL2hcJZqKneYY3Z703gEu6j3un4").build()

app.add_handler(CommandHandler("start", start))

print("Bot is running...")
app.run_polling()
