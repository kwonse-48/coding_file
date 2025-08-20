#07
#telegram_util.py
#텔레그램 전송

import requests

# ✅ 텔레그램 메시지 전송
    
#telegram message 4096자씩 나눠 텔레그램 메시지 전송

def send_long_telegram_message(token: str, chat_ids: list, full_text: str):
    """
    여러 chat_id 대상에게 텔레그램 메시지를 4000자 단위로 분할 전송
    """
    for chat_id in chat_ids:
      for i in range(0, len(full_text), 4000):
        part = full_text[i:i+4000]
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": part,
            "parse_mode": "Markdown",
        }
        resp = requests.post(url, data=payload)
        resp.raise_for_status()