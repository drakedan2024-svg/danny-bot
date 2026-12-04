import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8804979051:AAFBx1aQVXztGJz01bSM6KhT5nz_LHd_kBU"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Yo! I'm Danny's AI. I'm online even when Danny is offline. Send me a song name or ask me anything. Type /song <song name> to search song.")

async def song_search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Send like this: /song Asake Lonely At The Top")
        return
    query = " ".join(context.args)
    r = requests.get(f"https://itunes.apple.com/search?term={query}&media=music&limit=3")
    data = r.json()
    if data['resultCount'] == 0:
        await update.message.reply_text("I no find that song, try another name.")
        return
    for song in data['results']:
        msg = f"🎵 {song['trackName']} - {song['artistName']}\nAlbum: {song['collectionName']}\nPreview: {song['previewUrl']}"
        await update.message.reply_text(msg)

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "price" in text or "how much" in text:
        await update.message.reply_text("Price list: Send /song to search song, or ask me anything. Danny go reply you soon for order.")
    elif "hello" in text or "hi" in text or "yo" in text:
        await update.message.reply_text("Wassup! Na Danny AI be this. Danny dey offline now, but I dey here. Wetin you need?")
    elif "location" in text or "where" in text:
        await update.message.reply_text("We dey Lagos. Delivery available.")
    else:
        await update.message.reply_text(f"I hear you: '{update.message.text}'. Danny dey offline now, e go reply you soon. But you fit ask me for song with /song <name>")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("song", song_search))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
    print("Bot is running...")
    app.run_polling()

main()
