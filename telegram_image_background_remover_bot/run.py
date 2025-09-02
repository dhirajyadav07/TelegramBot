from src.bot import create_bot

if __name__ == "__main__":
    app = create_bot()
    print("🤖 Bot is running... Press CTRL+C to stop.")
    app.run_polling()
