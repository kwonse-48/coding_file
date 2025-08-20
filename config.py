#01
#config.py 
#공통 설정 값 전역 관리

import os
from dotenv import load_dotenv
load_dotenv()

#네이버 크롤링 뉴스 스크랩 개수
MAX_COUNT = int(os.getenv("MAX_COUNT", "15"))

#OpenAI 모델 이름, 최대 토큰 개수, 청크 사이즈
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "500"))
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "3"))

#엑셀 파일명 포맷
FNAME_FMT = "네이버_증권뉴스_요약_{timestamp}.xlsx"

#텔레그램 chat-bot ID
TG_CHAT_ID = os.getenv("TG_CHAT_ID")

#텔레그램 단톡방 ID
TG_CHAT_TOK_ROOM = os.getenv("TG_CHAT_TOK_ROOM")

#텔레그램 token 
TG_TOKEN = os.getenv("TG_TOKEN")
