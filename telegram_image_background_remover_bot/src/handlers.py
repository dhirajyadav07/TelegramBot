from telegram import Update
from telegram.ext import ContextTypes
from src.background_remover import remove_bg
import logging

logger = logging.getLogger(__name__)

async def handle_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        photo = await update.message.photo[-1].get_file()
        photo_bytes = await photo.download_as_bytearray()

        result = remove_bg(photo_bytes)

        await update.message.reply_photo(photo=result, caption="✅ Background Removed")
        logger.info(f"Processed image for user {update.message.from_user.id}")

    except Exception as e:
        logger.error(f"Error: {e}")
        await update.message.reply_text(f"❌ Error: {e}")
