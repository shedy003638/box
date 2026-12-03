
# 匯入需要使用的套件
import os
import requests
from bs4 import BeautifulSoup
import time

# 讀取 GitHub Secrets
token = os.environ["BOT_TOKEN"]
chat_id = os.environ["CHAT_ID"]

# 要查詢的股票
stock = ["1101", "2330"]

# 設定瀏覽器標頭
headers = {"User-Agent": "Mozilla/5.0"}

failed = False

# 依序查詢股票
for stockid in stock:

    try:
        # Yahoo 股市網址
        url = f"https://tw.stock.yahoo.com/quote/{stockid}.TW"

        # 發送請求
        r = requests.get(url, headers=headers, timeout=15)
        r.raise_for_status()

        # 解析網頁
        soup = BeautifulSoup(r.text, "html.parser")

        # 尋找股價
        price_tag = soup.find(
            "span",
            class_=lambda c: c and "Fz(32px)" in c
        )

        if price_tag:
            price = price_tag.get_text(strip=True)
            message = f"股票 {stockid} 最新股價為 {price} 元"
        else:
            message = f"股票 {stockid} 無法取得股價"
            failed = True

        # 顯示股價
        print(message)

        # Telegram API
        telegram_url = f"https://api.telegram.org/bot{token}/sendMessage"

        # 傳送訊息
        result = requests.post(
            telegram_url,
            data={
                "chat_id": chat_id,
                "text": message
            },
            timeout=15
        )

        if result.json().get("ok"):
            print("Telegram 傳送成功！")
        else:
            print("Telegram 傳送失敗！")
            print(result.json().get("description"))
            failed = True

    except NameError as e:
        print(f"股票 {stockid} 變數錯誤：{e}")
        failed = True

    except Exception as e:
        print(f"股票 {stockid} 查詢失敗：{type(e).__name__}")
        failed = True

    # 暫停 3 秒
    time.sleep(3)

if failed:
    raise SystemExit("部分查詢或傳送失敗")

print("全部股票查詢完成！")
