import os
import requests
import sys

def send_telegram_message(token, chat_id, text):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "Markdown"
    }
    
    response = None
    try:
        # 10s timeout to prevent hanging forever
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print("Message sent successfully to Telegram!")
    except requests.exceptions.RequestException as e:
        print(f"Error sending message: {e}")
        if response is not None:
             print(f"Response content: {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    message = os.environ.get("MESSAGE")

    missing = []
    if not bot_token: missing.append("TELEGRAM_BOT_TOKEN")
    if not chat_id: missing.append("TELEGRAM_CHAT_ID")
    if not message: missing.append("MESSAGE")
    
    if missing:
        print(f"Error: Missing required environment variables: {', '.join(missing)}")
        sys.exit(1)
        
    send_telegram_message(bot_token, chat_id, message)
