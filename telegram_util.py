#07
#telegram_util.py
#텔레그램 전송
# 텔레그램 전송 (안전/로깅/검증 강화)

import logging
import time
import html
import requests

TELEGRAM_API_BASE = "https://api.telegram.org"

# ✅ 텔레그램 메시지 전송

def _normalize_token(token: str) -> str:
    """
    토큰 앞에 'bot'을 붙여 저장한 실수를 정정하고, 공백/빈값 방지
    """
    t = (token or "").strip()
    if not t:
        raise ValueError("TG_TOKEN이 비었습니다. .env의 TG_TOKEN을 확인하세요.")
    if t.lower().startswith("bot"):
        t = t[3:]
    return t

def _mask(s: str, keep: int = 6) -> str:
    s = (s or "").strip()
    return s[:keep] + "..." if len(s) > keep else s

def validate_telegram(token: str, *chat_ids: str | int) -> None:
    """
    실행 초기에 토큰/채팅ID 사전검증 (getMe / getChat)
    """
    t = _normalize_token(token)
    base = f"{TELEGRAM_API_BASE}/bot{t}"
    r = requests.get(f"{base}/getMe", timeout=10)
    r.raise_for_status()
    logging.info(f"[TG] getMe OK: {r.text[:120]}")
    for cid in chat_ids:
        rr = requests.get(f"{base}/getChat", params={"chat_id": str(cid).strip()}, timeout=10)
        rr.raise_for_status()
        logging.info(f"[TG] getChat({cid}) OK: {rr.text[:120]}")
    

#telegram message 4096자씩 나눠 텔레그램 메시지 전송

def send_long_telegram_message(token: str, *chat_ids: list, full_text: str):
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