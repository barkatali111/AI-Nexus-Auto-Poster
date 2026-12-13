import os, requests, random, feedparser
from datetime import datetime

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()
DEVTO_API_KEY = os.getenv("DEVTO_API_KEY", "").strip()

CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def get_live_post():
    sources = [
        ("🤖 **OpenAI & ChatGPT News**", "https://news.google.com/rss/search?q=OpenAI+OR+ChatGPT+latest+update&hl=en-US&gl=US&ceid=US:en"),
        ("🚀 **Google Gemini & AI Updates**", "https://news.google.com/rss/search?q=Google+Gemini+AI+latest+news&hl=en-US&gl=US&ceid=US:en"),
        ("🔥 **Hot AI Tool on Reddit**", "https://www.reddit.com/r/artificial/.rss")
    ]
    category_name, url = random.choice(sources)
    try:
        feed = feedparser.parse(url, request_headers=HEADERS)
        if feed.entries:
            entry = random.choice(feed.entries[:5])
            return {"category": category_name, "title": entry.title, "link": entry.link}
    except Exception as e:
        print(f"Fetch Error: {e}")
    
    # FALLBACK POST (If internet fails, this will post)
    print("⚠️ Fetching failed. Using Fallback Post.")
    return {
        "category": "🤖 **Daily AI Tip**",
        "title": "Top 3 AI Tools You Should Use Today",
        "link": "https://t.me/AINexusH"
    }

def post_telegram(data):
    if not TG_TOKEN or not TG_CHAT_ID: 
        print("❌ Telegram Token missing.")
        return
    post = f"{data['category']}\n\n📌 **{data['title']}**\n\n🔗 **[Click Here to Read/Use]({data['link']})**\n\n👇 Join @AINexusH!"
    try:
        res = requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", json={"chat_id": TG_CHAT_ID, "text": post, "parse_mode": "Markdown", "disable_web_page_preview": False})
        if res.status_code == 200:
            print("✅ Telegram Post Successful!")
        else:
            print(f"❌ Telegram Error: {res.text}")
    except Exception as e:
        print(f"❌ Telegram Exception: {e}")

def post_devto(data):
    if not DEVTO_API_KEY: 
        print("❌ Dev.to Key missing.")
        return
    title = data['title'][:100] if len(data['title']) > 2 else "AI News Update"
    body = f"{data['category']}\n\nRead here: [{data['title']}]({data['link']})\n\n---\n*Join our [Telegram Channel]({CHANNEL_LINK})*"
    try:
        res = requests.post("https://dev.to/api/articles", headers={"api-key": DEVTO_API_KEY, "Content-Type": "application/json"}, json={"article": {"title": title, "published": True, "body_markdown": body, "tags": ["ai", "technology"]}})
        if res.status_code == 201: 
            print("✅ Dev.to Post Successful!")
        else:
            print(f"❌ Dev.to Error: {res.text}")
    except Exception as e:
        print(f"❌ Dev.to Exception: {e}")

if __name__ == "__main__":
    print(f"🚀 System Started at {datetime.now()}")
    data = get_live_post()
    print(f"📥 Fetched: {data['title']}")
    post_telegram(data)
    post_devto(data)
    print("🎉 ALL DONE!")
