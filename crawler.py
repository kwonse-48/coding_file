#02
#crawler.py
#크롤링 로직

import requests
from bs4 import BeautifulSoup
import pandas as pd
from config import MAX_COUNT

def crawl_naver_stock_news(max_count=MAX_COUNT) -> pd.DataFrame:
  url = "https://news.naver.com/breakingnews/section/101/258"
  headers = {"User-Agent":"Mozilla/5.0"}

  try:
    res = requests.get(url, headers=headers)
    res.raise_for_status()
  except Exception as e:
    print(f"[오류] 뉴스 크롤링 실패:{e}")
    return pd.DataFrame()

  soup = BeautifulSoup(res.text, "html.parser")
  items = soup.select(".sa_list > li")[:max_count]
  records=[]

  for it in items:
    title = it.select_one(".sa_text").get_text(strip=True) if it.select_one(".sa_text") else ""
    link_tag = it.select_one("a")
    link = link_tag["href"] if link_tag and link_tag.has_attr("href") else ""
    if link.startswith("/"):
        link = f"https://news.naver.com{link}"
    lede = it.select_one(".sa_text_lede").get_text(strip=True) if it.select_one(".sa_text_lede") else ""
    press = it.select_one(".sa_text_press").get_text(strip=True) if it.select_one(".sa_text_press") else ""
    time_txt = it.select_one(".sa_text_datetime").get_text(strip=True) if it.select_one(".sa_text_datetime") else ""

    full = ""
    if link.startswith("http"):
        try:
            art = requests.get(link, headers=headers)
            art.raise_for_status()
            art_soup = BeautifulSoup(art.text, "html.parser")
            full_tag =art_soup.select_one("div#newsct_article")
            if full_tag:
               full = full_tag.get_text(strip=True)
            else:
               full = "(본문 없음)"
        except Exception as e:
          full = f"(본문 수집 실패: {str(e)[:100]})"
    else:
      full = "(유효 링크 없음)"

    records.append({
       "제목": title, 
       "링크": link,
       "본문": full, 
       "요약_본문": lede, 
       "언론사": press, 
       "시간": time_txt
       })

  return pd.DataFrame(records)