import os, requests, random, feedparser, re
from datetime import datetime
from urllib.parse import urlparse

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()
DEVTO_API_KEY = os.getenv("DEVTO_API_KEY", "").strip()

CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def strip_html(text):
    clean = re.compile('<.*?>')
    return re.sub(clean, '', text).strip()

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
            raw_title = entry.title
            clean_title = re.split(r'\s[-|]\s', raw_title)[0].strip()
            
            if hasattr(entry, 'source') and hasattr(entry.source, 'title'):
                source = entry.source.title
            else:
                domain = urlparse(entry.link).netloc.lower()
                source = domain.replace('www.', '').split('.')[0].capitalize()
            
            summary = ""
            if hasattr(entry, 'summary'):
                summary = strip_html(entry.summary)
            
            return {
                "category": category_name, 
                "title": clean_title, 
                "link": entry.link, 
                "source": source,
                "summary": summary
            }
    except Exception as e:
        print(f"Fetch Error: {e}")
    
    return {
        "category": "🤖 **Daily AI Tip**",
        "title": "Top 3 AI Tools You Should Use Today",
        "link": "https://t.me/AINexusH",
        "source": "AI Nexus",
        "summary": "Discover the best AI tools to boost your productivity and start earning online today."
    }

def post_telegram(data):
    if not TG_TOKEN or not TG_CHAT_ID: return
    
    # Telegram Post: Complete Details + Actual Tool Link (No channel link)
    summary = data.get('summary', '')
    if len(summary) > 300: 
        summary = summary[:300] + "..." # Slightly longer details for channel
        
    post = (
        f"{data['category']}\n\n"
        f"📌 **{data['title']}**\n\n"
    )
    if summary:
        post += f"📝 {summary}\n\n"
        
    post += (
        f"🌐 **Source:** {data['source']}\n"
        f"🔗 **[Click Here to Read Full Article / Use Tool]({data['link']})**"
    )
    
    try:
        res = requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", 
                            json={"chat_id": TG_CHAT_ID, "text": post, "parse_mode": "Markdown", "disable_web_page_preview": False})
        if res.status_code == 200: print("✅ Telegram Post Successful!")
    except Exception as e:
        print(f"Telegram Error: {e}")

def post_devto(data):
    if not DEVTO_API_KEY: 
        print("❌ Dev.to Key is missing.")
        return
    
    title = data['title'][:80] 
    
    # Dev.to Post: Short teaser + Push to Telegram
    summary = data.get('summary', '')
    if len(summary) > 120: 
        summary = summary[:120] + "..." # Only 1-2 lines for outside platforms
        
    body = (
        f"### {data['title']}\n\n"
        f"{summary}\n\n"
        f"---\n"
        f"🔥 **Want to read the full details and access this AI tool?**\n\n"
        f"We post complete AI news, tools, and earning methods daily on our Telegram channel.\n\n"
        f"👉 **[Click Here to Join our Telegram Channel]({CHANNEL_LINK})** and get full access!"
    )
    
    url = "https://dev.to/api/articles"
    headers = {"api-key": DEVTO_API_KEY, "Content-Type": "application/json"}
    payload = {"article": {"title": title, "published": True, "body_markdown": body, "tags": ["ai", "technology", "news"]}}
    
    try:
        res = requests.post(url, json=payload, headers=headers)
        if res.status_code == 201: 
            print("✅ Dev.to Post Successful!")
        else:
            print(f"❌ Dev.to API Error: {res.text}")
    except Exception as e:
        print(f"❌ Dev.to Exception: {e}")

if __name__ == "__main__":
    print(f"🚀 System Started at {datetime.now()}")
    data = get_live_post()
    post_telegram(data)
    post_devto(data)
