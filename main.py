
import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ.get("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}"

def send_message(chat_id, text):
    requests.post(
        f"{API}/sendMessage",
        json={"chat_id": chat_id, "text": text},
        timeout=15
    )

@app.route("/", methods=["GET"])
def home():
    return "TH12 AUTO MANAGER is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}
    message = data.get("message", {})
    chat_id = message.get("chat", {}).get("id")
    text = message.get("text", "").strip()

    if not chat_id or not text:
        return "OK"

    if text == "/start":
        send_message(
            chat_id,
            "Welcome to TH12 AUTO MANAGER!\n\n"
            "Your Clash of Clans assistant is ready.\n"
            "Send /help to see commands."
        )

    elif text == "/help":
        send_message(
            chat_id,
            "/start - Start bot\n"
            "/help - Show commands\n"
            "/settag - Add player tag\n"
            "/status - Check setup status"
        )

    elif text.startswith("/settag "):
        tag = text.split(maxsplit=1)[1].strip()
        if tag.startswith("#") and len(tag) >= 5:
            send_message(
                chat_id,
                f"Player tag received: {tag}\n"
                "Official API connection will be configured next."
            )
        else:
            send_message(chat_id, "Invalid player tag.")

    elif text == "/status":
        send_message(
            chat_id,
            "Bot is online.\n"
            "Player API connection: Not configured yet."
        )

    else:
        send_message(chat_id, "Send /help to see available commands.")

    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
