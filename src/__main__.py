import os
import logging
import asyncio
from dotenv import load_dotenv
from telegram.ext import Application, CommandHandler

from cmds.start import start_command
from cmds.search import search_command

if os.name == "nt":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)


async def error_handler(update, context):
    logger.error("Exception while handling update:", exc_info=context.error)

    if update and update.effective_message:
        try:
            await update.effective_message.reply_text(
                "⚠️ An unexpected error occurred. Please try again."
            )
        except Exception:
            pass

def main():

    token = os.getenv("BOT_TOKEN")

    if not token:
        logger.error("❌ BOT_TOKEN not found in .env")
        return

    logger.info("Starting bot...")

    application = (
        Application.builder()
        .token(token)
        .concurrent_updates(False)
        .build()
    )

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("search", search_command))

    application.add_error_handler(error_handler)

    logger.info("Bot is running...")
    application.run_polling(
        allowed_updates=["message"],
        drop_pending_updates=True,
    )

if __name__ == "__main__":
    main()