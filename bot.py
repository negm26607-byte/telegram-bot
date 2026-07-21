from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN ="8891628455:AAFdq44NRsWTQMtkcHmKYxeFgHXF3F-EeWU"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بيك 👋 البوت شغال.")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "الأوامر:\n"
        "/start - تشغيل البوت\n"
        "/help - المساعدة\n"
        "/about - معلومات عن البوت"
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أنا بوت تيليجرام معمول باستخدام Python ❤️")


async def reply_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text == "السلام عليكم":
        await update.message.reply_text("وعليكم السلام ورحمة الله وبركاته 🌹")
    elif text == "ازيك":
        await update.message.reply_text("الحمد لله، إنت عامل إيه؟ 😊")
    else:
        await update.message.reply_text(f"أنت كتبت: {update.message.text}")


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_message))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
