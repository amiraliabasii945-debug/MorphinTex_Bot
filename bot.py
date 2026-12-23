import os
import json
import random
import urllib.request
import urllib.error

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_ID = "@Morphin_or"

POSTS = [
    "بعضی آدما رو باید دوست داشت، ولی از دور؛ خیلی دور. 🖤",
    "دیگه نه گله‌ای دارم، نه انتظاری. همین خودش یه جوابه.",
    "سکوت کردم، نه چون حرفی نبود؛ چون دیگه کسی ارزش شنیدن نداشت.",
    "گاهی آدم از چیزی که می‌خواست، فقط خاطره‌ش براش می‌مونه.",
    "قرار نبود غریبه بشیم، ولی انگار قسمت همین بود.",
    "بعضیا فقط وقتی بهت نیاز دارن، یادت می‌کنن.",
    "من عوض نشدم، فقط دیگه مثل قبل ساده نیستم.",
    "همه چی از یه جایی به بعد دیگه مهم نیست.",
    "حیف اون همه احترامی که خرج آدمای اشتباه شد.",
    "آدم یه روزی می‌رسه که حتی دلش هم نمی‌خواد توضیح بده.",
    "نه منتظر کسی‌ام، نه دنبال کسی؛ فقط خودم و آرامشم.",
    "بعضی رفتنا تموم شدن نیست، شروع فهمیدنه.",
    "قرار نیست هرکی اومد، موندنی باشه.",
    "گاهی بهترین جواب، نبودنته.",
    "از یه جایی به بعد، فقط نگاه می‌کنی و رد می‌شی. 🥀"
]

def send_post():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing!")

    message = random.choice(POSTS)

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHANNEL_ID,
        "text": message
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))

    if not result.get("ok"):
        raise RuntimeError(result.get("description", "Telegram error"))

    print("Post sent successfully!")

if __name__ == "__main__":
    send_post()