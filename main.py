import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.getenv('BOT_TOKEN')
ADMIN_ID = int(os.getenv('ADMIN_ID'))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    await update.message.reply_text(
        f"Salom {user.first_name}!👋\n\n"
        "Bu bot orqali siz adminga xabar yuborishingiz mumkin. "
        "Shunchaki xabaringizni yuboring!"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📝 Botdan foydalanish:\n"
        "1. Xohlagan xabaringizni yuboring\n"
        "2. Admin sizga javob beradi\n"
        "3. Barcha xabarlar anonim\n\n"
        "Bot sizning shaxsingizni oshkor qilmaydi!"
    )

async def handle_user_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_name = update.message.from_user.first_name
    message_text = update.message.text
    
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"📨 Yangi xabar:\n"
             f"Xabar: {message_text}\n"
             f"Foydalanuvchi ID: {user_id}\n"
             f"Ism: {user_name}\n\n"
             f"Javob berish: /reply_{user_id} javobingiz"
    )
    
    await update.message.reply_text("✅ Xabaringiz adminga yuborildi! Javobni kuting.")

async def handle_admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    
    if user_id != ADMIN_ID:
        await update.message.reply_text("❌ Sizga ruxsat yo'q!")
        return
    
    message_text = update.message.text
    
    if message_text.startswith('/reply_'):
        try:
            parts = message_text.split(' ', 1)
            target_user_id = int(parts[0].replace('/reply_', ''))
            reply_text = parts[1]
            
            await context.bot.send_message(
                chat_id=target_user_id,
                text=f"💌 Admin javobi:\n{reply_text}"
            )
            
            await update.message.reply_text("✅ Javob yuborildi!")
            
        except Exception as e:
            await update.message.reply_text("❌ Xato format: /reply_USER_ID javobingiz")

def main():
    application = Application.builder().token(BOT_TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_user_message))
    application.add_handler(MessageHandler(filters.TEXT & filters.COMMAND, handle_admin_reply))
    
    application.run_polling()

if __name__ == '__main__':
    main()
