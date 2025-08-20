#06
#main.py
#메인 실행, 전체 파이프라인 오케스트레이션
#텔레그램 전송

import time
import logging
from crawler import crawl_naver_stock_news
from chunker import chunked_summarize
from exporter import export_to_excel
from telegram_util import send_long_telegram_message
from config import TG_TOKEN, TG_CHAT_ID ,TG_CHAT_TOK_ROOM

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def main():
    start = time.time()#전체 수행 시간 측정 optional
    logging.info("뉴스 크롤링 시작")
    
    # 1) 크롤링
    df = crawl_naver_stock_news()
    if df.empty:
        logging.warning("📭 뉴스 없음: 종료")
        return

    # 2) 본문 전처리
    texts_with_links = []

    for idx, row in df.iterrows():
        body = row.get("본문", "").strip()
        link = row.get("링크", "").strip()
        
        if isinstance(body, str) and body:
             texts_with_links.append((body.strip(), link.strip()))  # ✅ 튜플로 저장

    if not texts_with_links:
        logging.warning("요약할 본문이 없습니다.")
        return

    logging.info(f"▶ 본문 개수: {len(texts_with_links)}")  
    logging.info(f"▶ 첫 번째 본문 샘플: {texts_with_links[0][0][:200]}")
    if not texts_with_links:
        logging.warning("메인 뉴스 본문 없음-요약 중단")
        return
    
    # 3) 요약
    try:
        overall_summary = chunked_summarize(texts_with_links)
    except Exception as e:
        logging.error(f"메인 요약 부분: {e}")
        return
    
    logging.info("=== 전체요약 미리보기 ===")
    logging.info(overall_summary[:1000])

    # 4) 텔레그램 전송
    try:
        send_long_telegram_message(
            TG_TOKEN, 
            TG_CHAT_ID,
            TG_CHAT_TOK_ROOM, 
            full_text=overall_summary
            )
        logging.info("📨 텔레그램 전송 완료")
    except Exception as e:
        logging.error(f"❌ 텔레그램 전송 실패: {e}")
    
    # 5) 엑셀 저장
    try:
        path = export_to_excel(df, overall_summary)
        logging.info(f"📁 엑셀 저장 완료: {path}")
    except Exception as e:
        logging.error(f"export_to_excel 에러: {e}")
        return
    
    # 6) 완료 시간 로깅
    elapsed = time.time() - start
    logging.info(f"✅ 전체 실행 시간: {elapsed:.2f}초")

if __name__ == "__main__":
    main()