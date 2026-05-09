from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters
)

TOKEN = "8641390691:AAG6Q4ppiWZZnQsTX0cZspSx2f7hYhJ8Qkw"

ADMIN_ID = 1393093906


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "اهلاً بك في منصة دكتور زورو ❤️\n\nازاي نقدر اساعدك؟"
    )


async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.message.from_user
    text = update.message.text

    msg = (
        f"📩 رسالة جديدة\n\n"
        f"👤 الاسم: {user.first_name}\n"
        f"🆔 ID: {user.id}\n\n"
        f"💬 الرسالة:\n{text}"
    )

    sent = await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=msg
    )

    context.bot_data[sent.message_id] = user.id

    await update.message.reply_text(
        "✅ تم ارسال رسالتك\n\nسيتم التواصل معك في اقرب وقت ❤️"
    )


async def admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if update.message.from_user.id != ADMIN_ID:
        return

    if not update.message.reply_to_message:
        return

    replied_msg_id = update.message.reply_to_message.message_id

    user_id = context.bot_data.get(replied_msg_id)

    if user_id:
        await context.bot.send_message(
            chat_id=user_id,
            text=update.message.text
        )


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.User(ADMIN_ID),
        forward_to_admin
    )
)

app.add_handler(
    MessageHandler(
        filters.TEXT & filters.User(ADMIN_ID),
        admin_reply
    )
)

print("Bot Running...")

app.run_polling()
