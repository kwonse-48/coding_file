# 4) 긴 텍스트 분할 유틸 (Excel 셀 제한 대비)

def split_text(text: str, max_chars: int = 30000) -> list[str]:
    return [text[i:i+max_chars] for i in range(0, len(text), max_chars)]