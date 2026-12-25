# Week 01：網路爬蟲概論與開發環境建置

崑山科技大學資訊工程學系 第115學年度 第1學期｜Python 爬蟲實務應用

## 檔案說明
- `hello.py`：確認 Python 執行環境正常
- `check_env.py`：檢查 `requests`、`beautifulsoup4`、`pandas`、`lxml`、`html5lib` 是否安裝完成
- `min_crawler_wikipedia.py`：使用 `requests` + `pandas.read_html` 爬取維基百科「臺灣行政區人口列表」並輸出 `output.csv`
- `requirements.txt`：本週所需套件清單

## 執行方式
```bash
pip install -r requirements.txt
python hello.py
python check_env.py
python min_crawler_wikipedia.py
```

## 資料授權
維基百科內容採 **CC BY-SA 4.0** 授權，使用時已標示來源。
