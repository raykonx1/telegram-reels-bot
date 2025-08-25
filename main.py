import os
from instagrapi import Client
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔑 توكن بوت تليجرام (من BotFather)
BOT_TOKEN = os.getenv("BOT_TOKEN")

# 🎥 تسجيل دخول انستا (سيشن آي دي)
INSTAGRAM_SESSIONID = os.getenv("INSTAGRAM_SESSIONID")

cl = Client()
cl.login_by_sessionid(INSTAGRAM_SESSIONID)

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "هلا 🙌 ابعثلي فيديو وگوللي العدد مثلاً: 5\n"
        "حتى أرفع نفس الفيديو 5 مرات ✅"
    )

# استقبال الفيديو
async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    video = update.message.video or update.message.document
    if not video:
        await update.message.reply_text("❌ لازم تبعث فيديو MP4")
        return

    # تحميل الفيديو
    file = await context.bot.get_file(video.file_id)
    file_path = "video.mp4"
    await file.download_to_drive(file_path)

    # العدد من الرسالة (اذا كتب رقم وية الفيديو)
    try:
        count = int(update.message.caption.strip()) if update.message.caption else 1
    except:
        count = 1

    await update.message.reply_text(f"📤 جاي أرفع الفيديو {count} مرة ...")

    success, fail = 0, 0
    for i in range(count):
        try:
            cl.clip_upload(file_path, f"🚀 رفع تلقائي رقم {i+1}")
            success += 1
        except Exception as e:
            fail += 1
            await update.message.reply_text(f"❌ خطأ بالمحاولة {i+1}: {e}")

    await update.message.reply_text(f"✅ تم رفع {success} 🎥 | ❌ فشل {fail}")

# 🚀 تشغيل البوت
app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.VIDEO | filters.Document.VIDEO, handle_video))

print("🤖 البوت شغال ...")
app.run_polling()