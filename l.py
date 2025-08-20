import logging
import os
import asyncio
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

TOKEN = os.getenv("8317645694:AAGshOqCgXI55PnO1BHfUbImIJFDBE0r58w")  # Render me add karna hoga

# Hacker style loading animation
async def hacker_loading(chat):
    loading_texts = [
        "Initializing System...",
        "Connecting to secure server...",
        "Bypassing Firewall...",
        "Loading [█░░░░░░░░░░] 10%",
        "Loading [███░░░░░░░░] 30%",
        "Loading [█████░░░░░░] 50%",
        "Loading [███████░░░] 70%",
        "Loading [██████████] 100%",
        "✅ System Access Granted!",
        "👾 Welcome to SYSTEM HACKER BOT 👾",
    ]
    for text in loading_texts:
        await chat.reply_text(f"```{text}```", parse_mode="MarkdownV2")
        await asyncio.sleep(1)

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await hacker_loading(update.message)

# /hackmode command
async def hackmode(update: Update, context: ContextTypes.DEFAULT_TYPE):
    replies = [
        "🛰 Scanning target...\n💻 Exploiting vulnerabilities...\n⚡ Access Granted!",
        "📡 Deploying malware...\n🔓 System Breached!\n🔥 Hack Successful!",
        "🔍 Tracking digital footprint...\n🕵️ Identity Exposed!\n✅ Mission Complete!"
    ]
    await update.message.reply_text(random.choice(replies))

# /scan command
async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    target = " ".join(context.args) if context.args else "Unknown Target"
    await update.message.reply_text(f"🔍 Scanning {target}...\n🛰 Ports Opened...\n⚡ Threats Found: 5")

# /iptrace command
async def iptrace(update: Update, context: ContextTypes.DEFAULT_TYPE):
    fake_ip = f"{random.randint(10,255)}.{random.randint(10,255)}.{random.randint(10,255)}.{random.randint(10,255)}"
    await update.message.reply_text(f"🌍 Tracing IP...\n📡 Target Location: Unknown\n🔗 IP: {fake_ip}")

# Main
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("hackmode", hackmode))
    app.add_handler(CommandHandler("scan", scan))
    app.add_handler(CommandHandler("iptrace", iptrace))

    print("👾 SYSTEM HACKER BOT Started...")
    app.run_polling()

if __name__ == "__main__":
    main()