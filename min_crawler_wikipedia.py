# min_crawler_wikipedia.py - 利用 pandas.read_html 爬取維基百科臺灣行政區人口列表並存成 CSV
# 資料來源：維基百科（CC BY-SA 4.0，使用需標示來源）
# URL：https://zh.wikipedia.org/wiki/臺灣行政區人口列表

import os
import sys
from io import StringIO

import pandas as pd
import requests

URL = "https://zh.wikipedia.org/wiki/臺灣行政區人口列表"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week01)"
}


def get_html():
    try:
        resp = requests.get(URL, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        print(f"[OK] 已從網路取得：{URL}（狀態碼 {resp.status_code}）")
        return resp.text, f"線上維基：{URL}"
    except requests.exceptions.RequestException as e:
        print(f"[錯誤] 取得網頁失敗：{repr(e)}")
        return None


def pick_table(tables):
    for df in tables:
        columns = [str(c) for c in df.columns]
        if any("人口" in c for c in columns):
            return df
    return tables[0]


def main():
    result = get_html()
    if result is None:
        sys.exit(1)
    html, source = result

    try:
        tables = pd.read_html(StringIO(html))
    except ValueError as e:
        print(f"[錯誤] 網頁中找不到可解析的表格：{repr(e)}")
        sys.exit(1)

    if not tables:
        print("[錯誤] 這個頁面沒有任何表格。")
        sys.exit(1)

    print(f"這個頁面總共找到 {len(tables)} 個表格")
    df = pick_table(tables)
    print("\n抓到的資料（前 5 列）：")
    print(df.head())

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.csv")
    df.to_csv(out_path, index=False, encoding="utf-8-sig")
    print(f"\n[完成] 已存檔：{out_path}（共 {len(df)} 列）")
    print(f"[資料來源] {source}")


if __name__ == "__main__":
    main()
