import os, requests, random, feedparser
from datetime import datetime

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def get_live_post():
    # Search Google News for the latest AI tools and earning methods
    queries = ["new+AI+tools", "online+earning+methods", "free+AI+software"]
    query = random.choice(queries)
    url = f"https://news.google.com/rss/search?q={query}&hl=en-US&gl=US&ceid=US:en"
    
    feed = feedparser.parse(url)
    if not feed.entries:
        return "🤖 **AI Update**\n\nCheck out the latest AI tools on our channel!\n\n👇 Join @AINexusH!"
    
    # Pick a random recent entry
    entry = random.choice(feed.entries[:5])
    title = entry.title
    link = entry.link
    
    # Format the post with the actual link
    post = f"🚀 **Latest AI & Earning Update**\n\n📌 **{title}**\n\n🔗 **[Click Here to Read/Use Tool]({link})**\n\n👇 Join @AINexusH for daily updates!"
    return post

def send_post():
    post = get_live_post()
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID, 
        "text": post, 
        "parse_mode": "Markdown",
        "disable_web_page_preview": False
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print(f"✅ Live Post successful at {datetime.now()}")
    else:
        print(f"❌ Failed: {response.text}")

if __name__ == "__main__":
    send_post()
