import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ChatJoinRequestHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bio_text = (
        "🤖 Hello! I’m your Auto Request Approver Bot.\n\n"
        "✅ My job is to automatically approve join requests "
        "in your channel/group. Just make me an Admin!"
    )
    # Send welcome + poster
    await update.message.reply_photo(
        photo="https://i.ibb.co/6HcL4ZL/telegram-bot.png",
        caption=bio_text
    )

# Approve requests automatically
async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.chat_join_request.chat.id
    user_id = update.chat_join_request.from_user.id
    await context.bot.approve_chat_join_request(chat_id, user_id)
    print(f"Approved: {user_id} in {chat_id}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(ChatJoinRequestHandler(approve))

    # Webhook setup for Render
    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        url_path=BOT_TOKEN,
        webhook_url=f"https://{os.environ.get('RENDER_EXTERNAL_HOSTNAME')}/{BOT_TOKEN}"
    )

if __name__ == "__main__":
    main()
