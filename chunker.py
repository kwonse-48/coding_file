#04
#chunker.py
#입력단계 청크 분할
#토큰 기반 청크 분할 및 단계 요약
import logging 
import tiktoken
from config import MODEL_NAME, MAX_TOKENS, CHUNK_SIZE
from summarizer import summarize_text

def count_tokens(text: str, model=MODEL_NAME) -> int:
    enc = tiktoken.get_encoding("cl100k_base")
    return len(enc.encode(text))

def chunk_texts(texts: list[str], max_tokens=MAX_TOKENS) -> list[str]:
    """본문 리스트를 토큰 한도에 맞춰 묶음(청크)별로 합친 문자열 리스트로 반환"""
    chunks, current = [], []
    cur_tokens = 0
    for t in texts:
        tok = count_tokens(t)
        # 초과되면 이전 것까지 묶어서 청크로 저장
        if cur_tokens + tok > max_tokens:
            if current:
                chunks.append("\n\n".join(current))
                current, cur_tokens = [], 0
        current.append(t)
        cur_tokens += tok
    if current:
        chunks.append("\n\n".join(current))
    return chunks

def chunked_summarize(texts_with_links: list[tuple[str, str]], chunk_size=CHUNK_SIZE) -> str:
    """청크별로 요약한 뒤, 다시 합쳐서 최종 요약"""
    """
    본문 + 링크 목록을 받아, 요약 후 각 요약에 해당 링크를 덧붙여 최종 요약 반환
    texts_with_links: List of (본문, 링크)
    """
    # ⚠️ str이 들어오면 강제로 list로 변환 (안정성 확보)
    if isinstance(texts_with_links, str):
        texts_with_links = [(texts_with_links,"")]

     # 본문만 따로 추출해서 청크 분할
    all_bodies = [f"{text.strip()}\n\n원문 링크: {link.strip()}" for text, link in texts_with_links if text.strip() and link.strip()]
    chunks = chunk_texts(all_bodies, max_tokens=chunk_size)
    #디버깅용 로그 추가 (청크 확인)
    
    if not chunks:
      logging.warning("📭 청크 없음: 분할 결과가 비어 있습니다.")
      return "요약할 본문이 없습니다."
    
    logging.info(f"✂ 총 {len(chunks)}개의 청크 생성됨")
    logging.info(f"🧪 첫 번째 청크 길이: {len(chunks[0])}자 / 토큰 수: {count_tokens(chunks[0])}")

     # 청크별 요약
    partials = []
    for i, chunk in enumerate(chunks):
        try: 
            summary = summarize_text(chunk)
            #summarize_text 응답이 비었을 경우 예외 처리
            if not summary.strip():
              logging.warning(f"[청크 {i+1}] 요약 결과가 비어 있음")
          
            partials.append(f"📰 청크 {i+1}\n{summary.strip()}")
        except Exception as e:
            logging.error(f"[청크 {i+1} 요약 실패] {e}")

    if not partials:
        return "요약 실패: 모든 청크 비어 있음"
    
    # 1차 요약 전체 통합
    full_summary = "\n\n".join(partials)

    # 다시 한 번 전체 요약 요약
    final_summary = summarize_text(full_summary)

    # 🔗 전체 링크도 아래에 정리해 붙이기
    # links = [link for _, link in texts_with_links if link.strip()]
    # if links:
    #     link_section = "\n\n📎 원문 링크 모음:\n" + "\n".join(f"- {link}" for link in links)
    #     final_summary += link_section
    
    # return final_summary
    

    return summarize_text("\n\n".join(partials))