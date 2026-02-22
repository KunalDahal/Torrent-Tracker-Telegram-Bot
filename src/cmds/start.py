from telegram import Update
from telegram.ext import ContextTypes

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /start is issued."""
    user = update.effective_user
    welcome_message = (
        f"👋 Hello {user.first_name}!\n\n"
        "I'm a Torrent Search Bot. I can search for torrents from Tokyo Toshokan and Nyaa.\n\n"
        "🔍 **Usage:**\n"
        "`/search <title> -f <smallest|largest> -o <ny|ts|ne>`\n\n"
        "**Example:**\n"
        "`/search pokemon -f largest -o ny`\n"
        "`/search one piece -f smallest -o ts`\n\n"
        "**Options:**\n"
        "• `-f`: Filter by size (smallest/largest)\n"
        "• `-o`: Select source (ny=nyaa, ts=tosho, ne=nbt)\n\n"
        "Results will be compiled into a Telegraph page and sent to you."
    )
    await update.message.reply_text(welcome_message, parse_mode='Markdown')