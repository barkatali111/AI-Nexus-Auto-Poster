import os, requests, random, feedparser
from datetime import datetime

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()

CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def reply_to_users():
    if not TG_TOKEN: return
    print("🤖 Checking for new user messages...")
    url = f"https://api.telegram.org/bot{TG_TOKEN}/getUpdates"
    try:
        response = requests.get(url).json()
        if not response.get("ok"): return

        for result in response.get("result", []):
            if "message" in result and "text" in result["message"]:
                chat_id = result["message"]["chat"]["id"]
                text = result["message"]["text"]
                update_id = result["update_id"]

                if text == "/start":
                    reply_text = f"🎁 Welcome to AI Nexus!\n\nTo get your **50 Free AI Tools**, please join our official channel first:\n\n👇 **Click here to Join:** {CHANNEL_LINK}\n\nAfter joining, send /start again to get your reward!"
                    send_url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
                    requests.post(send_url, json={"chat_id": chat_id, "text": reply_text, "parse_mode": "Markdown"})
                    print(f"✅ Replied to user {chat_id}")
                    requests.get(f"https://api.telegram.org/bot{TG_TOKEN}/getUpdates?offset={update_id + 1}")
    except Exception as e:
        print(f"Reply Error: {e}")

def get_live_post():
    sources = [
        ("🤖 **OpenAI & ChatGPT News**", "https://news.google.com/rss/search?q=OpenAI+OR+ChatGPT+latest+update&hl=en-US&gl=US&ceid=US:en"),
        ("🚀 **Google Gemini & AI Updates**", "https://news.google.com/rss/search?q=Google+Gemini+AI+latest+news&hl=en-US&gl=US&ceid=US:en"),
        ("🔥 **Hot AI Tool on Reddit**", "https://www.reddit.com/r/artificial/.rss"),
        ("💡 **AI Community Discussion**", "https://www.reddit.com/r/OpenAI/.rss"),
        ("🚀 **New AI Tool Launched Today**", "https://www.producthunt.com/feed?category=ai")
    ]
    
    category_name, url = random.choice(sources)
    try:
        feed = feedparser.parse(url, request_headers=HEADERS)
        if not feed.entries: return None
        entry = random.choice(feed.entries[:5])
        title = entry.title
        link = entry.link
        if "submitted by" in title:
            title = title.split("submitted by")[0].strip()
        return {"category": category_name, "title": title, "link": link}
    except Exception:
        return None

def post_telegram(data):
    if not TG_TOKEN or not TG_CHAT_ID: return
    post = f"{data['category']}\n\n📌 **{data['title']}**\n\n🔗 **[Click Here to Read/Use]({data['link']})**\n\n💬 *What do you think about this update? Share your thoughts below!* 👇"
    try:
        requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", json={"chat_id": TG_CHAT_ID, "text": post, "parse_mode": "Markdown", "disable_web_page_preview": False})
        print("✅ Telegram Post Successful")
    except Exception as e:
        print(f"Telegram Post Error: {e}")

def post_telegraph(data):
    try:
        acc_res = requests.post("https://api.telegra.ph/createAccount", data={"short_name": "AI Nexus", "author_name": "AI Nexus Bot"}).json()
        if not acc_res.get("ok"): return
        token = acc_res["result"]["access_token"]
        content = [
            {"tag": "p", "children": [data['category']]},
            {"tag": "h3", "children": [data['title']]},
            {"tag": "p", "children": ["Read the full story here: ", {"tag": "a", "attrs": {"href": data['link']}, "children": ["Click Here"]}]},
            {"tag": "p", "children": [{"tag": "a", "attrs": {"href": CHANNEL_LINK}, "children": ["Join our Telegram for daily AI updates!"]}]}
        ]
        requests.post("https://api.telegra.ph/createPage", data={"access_token": token, "title": data['title'][:256], "author_name": "AI Nexus", "content": content, "return_content": False})
        print("✅ Telegraph Post Successful")
    except Exception as e:
        print(f"Telegraph Post Error: {e}")

def ping_search_engines(data):
    try:
        encoded_url = requests.utils.quote(data['link'])
        requests.get(f"https://www.google.com/ping?sitemap={encoded_url}", headers=HEADERS)
        print("✅ Search Engines Pinged")
    except Exception as e:
        print(f"Ping Error: {e}")

if __name__ == "__main__":
    print(f"🚀 System Started at {datetime.now()}")
    reply_to_users()
    data = get_live_post()
    if data:
        print(f"📥 Posting: {data['title']}")
        post_telegram(data)
        post_telegraph(data)
        ping_search_engines(data)
        print("🎉 ALL SYSTEMS DONE!")
    else:
        print("❌ No news found.")
