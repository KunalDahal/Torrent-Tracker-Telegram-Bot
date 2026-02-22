from telegram import Update

async def send_telegraph_page(update: Update, telegraph_url: str):
    if not telegraph_url:
        await update.message.reply_text("❌ Failed to create page.")
        return
    
    await update.message.reply_text(
        f"✅ Search complete!\n\n"
        f"📄 View results on Telegraph:\n{telegraph_url}"
    )

async def send_error_message(update: Update, text: str):
    await update.message.reply_text(f"❌ {text}")