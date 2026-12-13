import os, requests, random, feedparser
from datetime import datetime

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def get_live_post():
    # Specific top AI companies and general AI tools/news
    categories = [
        ("🤖 **OpenAI & ChatGPT News**", "OpenAI+OR+ChatGPT+latest+update+news"),
        ("🚀 **Google Gemini Updates**", "Google+Gemini+AI+latest+news"),
        ("🧠 **Anthropic Claude News**", "Anthropic+Claude+AI+latest+updates"),
        ("💻 **Microsoft Copilot & AI**", "Microsoft+Copilot+AI+latest+news"),
        ("🌐 **Meta AI & Tech News**", "Meta+AI+Llama+latest+updates"),
        ("🎬 **New AI Video & Image Tools**", "new+AI+video+generator+image+tools"),
        ("💸 **Make Money with AI**", "make+money+online+using+AI+tools"),
        ("📈 **AI Crypto & Trading**", "AI+crypto+trading+bots+news")
    ]
    
    # Pick a random category for this run
    category_name, query = random.choice(categories)
    
    # Fetch live RSS feed from Google News
    url = f"https://news.google.com/rss/search?q={query}&hl=en-US&gl=US&ceid=US:en"
    feed = feedparser.parse(url)
    
    if not feed.entries:
        return None
    
    # Shuffle to guarantee different posts every 3 hours
    entries = list(feed.entries)
    random.shuffle(entries)
    
    # Pick the freshest entry
    entry = entries[0]
    title = entry.title
    link = entry.link
    
    # Format the final post
    post = f"{category_name}\n\n📌 **{title}**\n\n🔗 **[Click Here to Read/Use]({link})**\n\n👇 Join @AINexusH for daily AI updates!"
    return post

def send_post():
    post = get_live_post()
    if not post:
        print("❌ No new AI news found at this moment. Skipping.")
        return

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID, 
        "text": post, 
        "parse_mode": "Markdown",
        "disable_web_page_preview": False
    }
    
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print(f"✅ Live AI Post successful at {datetime.now()}")
    else:
        print(f"❌ Failed: {response.text}")

if __name__ == "__main__":
    send_post()
