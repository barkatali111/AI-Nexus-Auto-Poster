import os, requests, random, feedparser
from datetime import datetime

# ---------------- SECRETS (Optional - Bot skips if empty) ----------------
TG_TOKEN = os.getenv("TELEGRAM_TOKEN")
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK_URL")
SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK_URL")

CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def get_live_post():
    sources = [
        ("🤖 **OpenAI & ChatGPT News**", "https://news.google.com/rss/search?q=OpenAI+OR+ChatGPT+latest+update&hl=en-US&gl=US&ceid=US:en"),
        ("🚀 **Google Gemini & AI Updates**", "https://news.google.com/rss/search?q=Google+Gemini+AI+latest+news&hl=en-US&gl=US&ceid=US:en"),
        ("🔥 **Hot AI Tool on Reddit**", "https://www.reddit.com/r/artificial/.rss"),
        ("💡 **AI Community Discussion**", "https://www.reddit.com/r/OpenAI/.rss"),
        ("🚀 **New AI Tool Launched Today**", "https://www.producthunt.com/feed?category=ai"),
        ("📈 **AI Crypto & Trading**", "https://news.google.com/rss/search?q=AI+crypto+trading+bot+news&hl=en-US&gl=US&ceid=US:en")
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
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

# --- 1. AUTO-POST TO TELEGRAM ---
def post_telegram(data):
    if not TG_TOKEN or not TG_CHAT_ID: return
    post = f"{data['category']}\n\n📌 **{data['title']}**\n\n🔗 **[Click Here to Read/Use]({data['link']})**\n\n💬 *What do you think about this update? Share your thoughts below!* 👇"
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": TG_CHAT_ID, "text": post, "parse_mode": "Markdown", "disable_web_page_preview": False})

# --- 2. AUTO-POST TO TELEGRAPH (No Keys Needed) ---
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
        page_res = requests.post("https://api.telegra.ph/createPage", data={"access_token": token, "title": data['title'][:256], "author_name": "AI Nexus", "content": content, "return_content": False}).json()
        if page_res.get("ok"):
            print(f"✅ Telegraph Auto-Post Live: {page_res['result']['url']}")
    except Exception as e:
        print(f"Telegraph Error: {e}")

# --- 3. AUTO-POST TO DISCORD/SLACK (If Webhook provided) ---
def post_discord(data):
    if not DISCORD_WEBHOOK: return
    post = f"{data['category']}\n\n**{data['title']}**\n\nRead more: {data['link']}\nJoin Telegram: {CHANNEL_LINK}"
    requests.post(DISCORD_WEBHOOK, json={"content": post})

def post_slack(data):
    if not SLACK_WEBHOOK: return
    post = f"{data['category']}\n\n*{data['title']}*\n\n<{data['link']}|Read More>\n<{CHANNEL_LINK}|Join Telegram>"
    requests.post(SLACK_WEBHOOK, json={"text": post})

# --- 4. GOOGLE SEARCH ENGINE PING (Magic Traffic) ---
def ping_search_engines(data):
    # This forces Google and Bing to crawl the post immediately
    try:
        encoded_url = requests.utils.quote(data['link'])
        # Ping Google
        requests.get(f"https://www.google.com/ping?sitemap={encoded_url}", headers=HEADERS)
        # Ping Bing
        requests.get(f"https://www.bing.com/ping?sitemap={encoded_url}", headers=HEADERS)
        print("✅ Search Engines Pinged for Traffic!")
    except Exception as e:
        print(f"Ping Error: {e}")

# ---------------- MAIN ENGINE ----------------
if __name__ == "__main__":
    print(f"🚀 System Started at {datetime.now()}")
    data = get_live_post()
    
    if data:
        print(f"📥 Fetched Live News: {data['title']}")
        
        # Run all posting modules
        post_telegram(data)
        post_telegraph(data)
        post_discord(data)
        post_slack(data)
        ping_search_engines(data)
        
        print(f"🎉 ALL SYSTEMS DONE. CHECK YOUR CHANNEL!")
    else:
        print("❌ No AI news found right now. Will try next time.")
