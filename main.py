import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("8588368099:AAH1Y22cKFZrjIOottJfu0qW1eK96K5rq6Y")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 ForexGPT-Bot ist online! Tippe /xauusd_r1 um eine Analyse zu starten.")

async def xauusd_r1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📡 Abruf läuft... bitte kurz warten ⏳")

    try:
        # Beispiel-Datenquelle (später ForexGPT-API)
        data = requests.get("https://api.coindesk.com/v1/bpi/currentprice/USD.json").json()
        price = data["bpi"]["USD"]["rate"]
        await update.message.reply_text(f"📈 Beispiel-Preis (BTC/USD): {price}\n🔧 XAU/USD-Logik kann hier ergänzt werden.")
    except Exception as e:
        await update.message.reply_text(f"⚠️ Fehler: {e}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("xauusd_r1", xauusd_r1))

if __name__ == "__main__":
    import asyncio
    try:
        asyncio.run(app.run_polling())
    except (KeyboardInterrupt, SystemExit):
        print("Bot beendet.")