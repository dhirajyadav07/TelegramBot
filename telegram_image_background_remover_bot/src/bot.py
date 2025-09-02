from telegram.ext import Application, MessageHandler, filters
from src.handlers import handle_image
from config import TOKEN, LOG_FILE
import logging

def setup_logging():
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )
    logging.getLogger().addHandler(logging.StreamHandler())

def create_bot():
    setup_logging()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.PHOTO, handle_image))
    return app
