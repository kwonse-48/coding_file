#05
#exporter.py
#뉴스자료 요약본 엑셀화 저장

import pandas as pd
import os
from datetime import datetime
from config import FNAME_FMT
from utils import split_text

def export_to_excel(df: pd.DataFrame, overall_summary: str):
    #텍스트 분할
    summary_parts = split_text(overall_summary)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    # ✅ 저장 경로 설정
    save_dir = r"C:\Users\Administrator\Desktop\news_pipline_1\엑셀파일"
    os.makedirs(save_dir, exist_ok=True)

    # ✅ 전체 경로 포함한 파일명 생성
    fname = os.path.join(save_dir, FNAME_FMT.format(timestamp=timestamp))
    
    with pd.ExcelWriter(fname, engine="openpyxl") as writer:
        # ✅ 원본 기사 저장
        df.to_excel(writer, sheet_name="기사원본", index=False)
        # ✅ 전체요약 → 여러 셀(행)로 분할 저장
        summary_df = pd.DataFrame([summary_parts])
        summary_df.to_excel(writer, sheet_name="전체요약", index=False)
    print(f"✅ 저장 완료: {fname}")

    
