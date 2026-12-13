import os, requests, random, feedparser, re, html
from datetime import datetime
from urllib.parse import urlparse
from bs4 import BeautifulSoup

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()

CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

def clean_html(raw_html):
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', raw_html)
    return html.unescape(cleantext).strip()

def get_article_summary(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=7)
        soup = BeautifulSoup(response.text, 'html.parser')
        desc = soup.find('meta', attrs={'name': 'description'}) or soup.find('meta', attrs={'property': 'og:description'})
        if desc and desc.get('content'):
            text = clean_html(desc.get('content'))
            if "Comprehensive up-to-date news" not in text:
                return text
    except Exception:
        pass
    return None

def format_features(summary, category):
    # Smartly format the text with emojis
    sentences = [s.strip() for s in re.split(r'(?<=[.!?]) +', summary) if len(s.strip()) > 15]
    formatted_text = ""
    emojis = ["✨", "🚀", "💡", "📌"]
    
    # Add extracted sentences as features
    for i, sentence in enumerate(sentences[:3]):
        if not sentence.endswith('.'): sentence += '.'
        formatted_text += f"{emojis[i % len(emojis)]} **{sentence}**\n"
        
    # Add category-specific features if text is too short
    if len(formatted_text) < 50:
        if "Video" in category:
            formatted_text += "🎥 **Create videos from text prompts**\n🎙️ **Add AI voices and avatars**\n"
        elif "Image" in category:
            formatted_text += "🖼️ **Generate HD images in seconds**\n🎨 **AI-powered photo editing**\n"
        else:
            formatted_text += "⚡ **Automate your daily workflow**\n📈 **Boost your productivity**\n"
            
    return formatted_text.strip()

def get_live_post():
    sources = [
        ("🎬 **AI Video Generator**", "https://news.google.com/rss/search?q=new+AI+video+generator+tool+free&hl=en-US&gl=US&ceid=US:en"),
        ("🎨 **AI Image Generator**", "https://news.google.com/rss/search?q=free+AI+image+generator+tool&hl=en-US&gl=US&ceid=US:en"),
        ("🚀 **New AI Tool Launch**", "https://news.google.com/rss/search?q=new+AI+tool+launch+free&hl=en-US&gl=US&ceid=US:en"),
        ("🔥 **Trending AI Tool**", "https://www.producthunt.com/feed?category=artificial-intelligence")
    ]
    
    category_name, url = random.choice(sources)
    try:
        feed = feedparser.parse(url, request_headers=HEADERS)
        if feed.entries:
            entry = random.choice(feed.entries[:5])
            
            raw_title = clean_html(entry.title)
            clean_title = re.split(r'\s[-|]\s', raw_title)[0].strip()
            
            if hasattr(entry, 'source') and hasattr(entry.source, 'title'):
                source = clean_html(entry.source.title)
            else:
                domain = urlparse(entry.link).netloc.lower()
                source = domain.replace('www.', '').split('.')[0].capitalize()
            
            summary = get_article_summary(entry.link)
            if not summary and hasattr(entry, 'summary'):
                summary = clean_html(entry.summary)
                
            if not summary or summary == clean_title or len(summary) < 20:
                summary = "This powerful AI tool is designed to make your life easier by generating high-quality content instantly."
            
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
        "category": "🚀 **New AI Tool Launch**",
        "title": "Top 5 Free AI Tools of 2027",
        "link": "https://t.me/AINexusH",
        "source": "AI Nexus",
        "summary": "Discover the best new AI tools for video generation, image creation, and text automation."
    }

def post_telegram(data):
    if not TG_TOKEN or not TG_CHAT_ID: return
    
    # Format the summary into bulleted features with emojis
    features_text = format_features(data.get('summary', ''), data['category'])
    
    post = (
        f"{data['category']}\n\n"
        f"🔥 **Tool Name:** {data['title']}\n\n"
        f"💡 **Features & Overview:**\n"
        f"{features_text}\n\n"
        f"🔗 **[Click Here to Try the Tool]({data['link']})**\n"
        f"🌐 **Source:** {data['source']}"
    )
    
    try:
        res = requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", 
                            json={"chat_id": TG_CHAT_ID, "text": post, "parse_mode": "Markdown", "disable_web_page_preview": False})
        if res.status_code == 200: print("✅ Telegram Post Successful!")
    except Exception as e:
        print(f"Telegram Error: {e}")

if __name__ == "__main__":
    print(f"🚀 System Started at {datetime.now()}")
    data = get_live_post()
    post_telegram(data)
