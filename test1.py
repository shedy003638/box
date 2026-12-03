
import requests
from bs4 import BeautifulSoup
import time
from getpass import getpass

# 輸入 Telegram 機器人 Token
token = getpass("請輸入你的 Bot Token：")

# 輸入 Telegram Chat ID
chat_id = input("請輸入你的 Chat ID：")

# 要查詢的股票代號
stock = ["1101", "2330"]

# 設定瀏覽器標頭
headers = {"User-Agent": "Mozilla/5.0"}

# 依序查詢股票
for stockid in stock:

    try:
        # Yahoo 股市網址
        url = f"https://tw.stock.yahoo.com/quote/{stockid}.TW"

        # 發送請求
        r = requests.get(url, headers=headers, timeout=15)
        r.raise_for_status()

        # 解析 HTML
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

        # 顯示查詢結果
        print(message)

        # Telegram 傳送訊息
        telegram_url = f"https://api.telegram.org/bot{token}/sendMessage"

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

    except Exception as e:
        print(f"股票 {stockid} 查詢失敗：{type(e).__name__}")

    # 暫停 3 秒
    time.sleep(3)

print("全部股票查詢完成！")
