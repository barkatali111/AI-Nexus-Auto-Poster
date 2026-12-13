import os, requests, random, feedparser, re, html
from datetime import datetime
from urllib.parse import urlparse
from bs4 import BeautifulSoup

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()
DEVTO_API_KEY = os.getenv("DEVTO_API_KEY", "").strip()

CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def clean_html(raw_html):
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', raw_html)
    return html.unescape(cleantext).strip()

# NEW: Fetch the actual paragraph from the website
def get_article_summary(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=7)
        soup = BeautifulSoup(response.text, 'html.parser')
        # Try to find the meta description first
        desc = soup.find('meta', attrs={'name': 'description'}) or soup.find('meta', attrs={'property': 'og:description'})
        if desc and desc.get('content'):
            return clean_html(desc.get('content'))
        
        # If no meta description, try to get the first few <p> tags
        paragraphs = soup.find_all('p')
        text = " ".join([p.get_text() for p in paragraphs[:3]])
        if len(text) > 50:
            return clean_html(text)[:400] + "..."
    except Exception as e:
        print(f"Scraper Error: {e}")
    return None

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
            
            # Clean Title
            raw_title = clean_html(entry.title)
            clean_title = re.split(r'\s[-|]\s', raw_title)[0].strip()
            
            # Dynamic Source
            if hasattr(entry, 'source') and hasattr(entry.source, 'title'):
                source = entry.source.title
            else:
                domain = urlparse(entry.link).netloc.lower()
                source = domain.replace('www.', '').split('.')[0].capitalize()
            
            # Get the REAL summary from the article page
            summary = get_article_summary(entry.link)
            
            # If scraper fails, fallback to RSS summary (cleaned)
            if not summary and hasattr(entry, 'summary'):
                summary = clean_html(entry.summary)
                
            # Final fallback to avoid same title/summary
            if not summary or summary == clean_title:
                summary = "Click the link below to read the complete details and access the AI tool."
            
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
    
    # Limit summary to avoid Telegram limit (4096 chars)
    summary = data.get('summary', '')
    if len(summary) > 500: 
        summary = summary[:500] + "..."
        
    post = f"{data['category']}\n\n📌 **{data['title']}**\n\n"
    if summary:
        post += f"📝 {summary}\n\n"
    post += f"🌐 **Source:** {data['source']}\n🔗 **[Click Here to Read Full Article]({data['link']})**"
    
    try:
        res = requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", 
                            json={"chat_id": TG_CHAT_ID, "text": post, "parse_mode": "Markdown", "disable_web_page_preview": False})
        if res.status_code == 200: print("✅ Telegram Post Successful!")
    except Exception as e:
        print(f"Telegram Error: {e}")

# Dev.to remains disabled due to previous flag
def post_devto(data):
    print("Dev.to posting skipped (Account flagged).")

if __name__ == "__main__":
    print(f"🚀 System Started at {datetime.now()}")
    data = get_live_post()
    post_telegram(data)
    post_devto(data)
