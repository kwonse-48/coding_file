#03
#summarzer.py
#OpenAI 뉴스 요약 호출
#출력 단계 토큰 자동 연결

from openai import OpenAI
from openAI_API_Key import OPENAI_API_KEY
from config import MODEL_NAME, MAX_TOKENS
import textwrap
import re

client = OpenAI(api_key = OPENAI_API_KEY) 

def summarize_text(text: str) -> str:
     # 1) 시스템 메시지로 역할을 지정
    system_msg = {
    "role": "system",
    "content": (
        "당신은 20개 이상의 경제 뉴스를 빠르게 읽고, 중복되는 이슈는 하나로 통합하고, "
        "가장 중요한 주제들을 중심으로 핵심 요약만 제공하는 요약 전문가입니다. "
        "사용자가 빠르게 읽고 이해할 수 있도록 주제별로 간단하고 명료하게 정리하세요."
    )
      
    }

    user_prompt = textwrap.dedent(f"""\
       아래는 다수의 경제 뉴스 원문입니다.

  🧩 [조건 1] 유사 주제 병합  
  - 같은 주제나 키워드가 반복될 경우, **하나로 묶어 요약**해 주세요.  
  - 예: ETF 관련 뉴스, 무역 이슈, 리츠 상품, 특정 기업 이슈 등  

  🏷️ [조건 2] 주제당 1~2줄 요약  
  - **각 주제는 1~2줄 내외로 간결하고 명확하게** 작성  
  - 관련 **기업명 또는 기관명은 꼭 포함** (예: 삼성전자, 한화, 테슬라 등)  

  🔍 [조건 3] 중요도 구분  
  - **핵심 이슈는 ⭐로 시작하고 상단에 정리**,  
  - **그 외 일반 이슈는 📎로 구분해 하단에 정리**  
  - 예:  
      ⭐ [미중 무역전쟁]: ...  
      📎 [ETF 상장]: ...  

  📦 [조건 4] 전체 출력 제한  
  - **최대 10개 이하의 주제로 요약**해 주세요.  
  - 불필요한 연예/사건성 기사는 과감히 생략해도 됩니다.  
  - 요약이 길어질 경우 적절히 줄이거나 이어서 출력해 주세요.
                                  
  🔗 5. **각 항목 끝에 '원문 링크' 포함 필수**  
  - 누락 시 중요한 정보 손실로 간주함
  - 아래 예시처럼 형식을 맞춰 주세요
  -요약 하단에 붙는 '⭐ 또는 📎 원문 링크 모음:' 이하 삭제

  📋 [출력 예시 형식]  

  ⭐ [핵심 주제명]: 관련 이슈를 통합해 요약한 문장 (1~2줄)
  원문 링크: https://n.news.naver.com/mnews/article/014/0005384757  
                                  
  📎 [일반 주제명]: 관련 이슈를 요약한 문장 (1~2줄)  
  원문 링크: https://n.news.naver.com/mnews/article/011/0004515282
                                  
  💡 참고: 하나의 주제가 끝나면 가독성을 위해 **빈 줄**을 넣어 주세요.
    
  뉴스 원문:  
    \"\"\"{text}\"\"\"
    """)
    
    messages=[
        system_msg,
        {"role": "user", "content":  user_prompt}]
    
    summary = ""

    """단일 텍스트 요약"""
    while True:
        try:
            resp = client.chat.completions.create(
               model=MODEL_NAME,
               messages=messages,
               temperature=0.3,
               max_tokens=MAX_TOKENS
               )
        except Exception as e:
            print(f"[오류] 출력 단계 청크 분할: {e}")
            break
        
        chunk = resp.choices[0].message.content or ""
        summary +=chunk
        # 더 이상 토큰 한도에 걸리지 않았다면 종료
        if resp.choices[0].finish_reason !='length':
            break
        #이어받기 지시
        messages.append({"role": "assistant", "content": chunk})
        messages.append({"role": "user", "content": "계속 요약해줘"})
    return summary.strip()

# def remove_footer_links(text: str) -> str:
#       """'⭐ 또는 📎 원문 링크 모음:' 포함 이후 텍스트 제거"""
#       return re.sub(r"\n?[⭐📎]\s*원문 링크 모음:.*", "", text, flags=re.DOTALL).strip()

   
