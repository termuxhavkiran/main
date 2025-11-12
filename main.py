from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from handlers.base_handler import start_handler

async def main():
    app = ApplicationBuilder().token("YOUR_TELEGRAM_BOT_TOKEN").build()
    app.add_handler(CommandHandler("start", start_handler))
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())