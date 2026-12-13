import os, requests, random, feedparser, re
from datetime import datetime
from urllib.parse import urlparse

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()
DEVTO_API_KEY = os.getenv("DEVTO_API_KEY", "").strip()

CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

# 1. Function to clean the messy RSS titles
def clean_title(raw_title):
    # Removes things like " - blog.google", " | TechCrunch", etc.
    cleaned = re.split(r'\s[-|]\s', raw_title)[0]
    return cleaned.strip()

# 2. Function to detect the source name from the link
def get_source_name(url):
    domain = urlparse(url).netloc.lower()
    if 'google' in domain: return 'Google Blog'
    if 'openai' in domain: return 'OpenAI'
    if 'reddit' in domain: return 'Reddit Community'
    if 'producthunt' in domain: return 'Product Hunt'
    if 'theverge' in domain: return 'The Verge'
    if 'techcrunch' in domain: return 'TechCrunch'
    # Default fallback
    return domain.replace('www.', '').split('.')[0].capitalize()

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
            clean_t = clean_title(raw_title)
            source = get_source_name(entry.link)
            return {"category": category_name, "title": clean_t, "link": entry.link, "source": source}
    except Exception as e:
        print(f"Fetch Error: {e}")
    
    return {
        "category": "🤖 **Daily AI Tip**",
        "title": "Top 3 AI Tools You Should Use Today",
        "link": "https://t.me/AINexusH",
        "source": "AI Nexus"
    }

def post_telegram(data):
    if not TG_TOKEN or not TG_CHAT_ID: 
        return
    
    # Beautiful Professional Post Format
    post = (
        f"{data['category']}\n\n"
        f"📌 **{data['title']}**\n\n"
        f"🌐 **Source:** {data['source']}\n"
        f"🔗 **[Click Here to Read Full Article]({data['link']})**\n\n"
        f"👇 Join @AINexusH for daily updates!"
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
    body = (
        f"# {data['title']}\n\n"
        f"**Category:** {data['category']}\n"
        f"**Source:** {data['source']}\n\n"
        f"Read the full story here: [{data['title']}]({data['link']})\n\n"
        f"---\n"
        f"*Join our [Telegram Channel]({CHANNEL_LINK}) for daily AI updates!*"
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
