import os, requests, random, feedparser
from datetime import datetime

TG_TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()
TG_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()

CHANNEL_USERNAME = "@AINexusH"
CHANNEL_LINK = "https://t.me/AINexusH"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

# The actual GIFT (50 Free AI Tools list)
AI_TOOLS_GIFT = """
🎉 **Welcome to AI Nexus! Here is your Gift.**

Here are the Top 10 AI Tools out of 50 to supercharge your workflow:

1. **ChatGPT** (Text & Coding) - https://chat.openai.com
2. **Claude AI** (Long Docs) - https://claude.ai
3. **Leonardo AI** (Image Gen) - https://leonardo.ai
4. **Canva AI** (Design) - https://canva.com
5. **Suno AI** (Music Gen) - https://suno.com
6. **Runway ML** (Video Gen) - https://runwayml.com
7. **Gamma App** (Presentations) - https://gamma.app
8. **Perplexity AI** (Search) - https://perplexity.ai
9. **ElevenLabs** (Voice Gen) - https://elevenlabs.io
10. **Hugging Face** (AI Models) - https://huggingface.co

*(The remaining 40 tools are posted daily on our channel!)*

👇 **Join our channel** @AINexusH for daily updates!
"""

def check_membership(user_id):
    url = f"https://api.telegram.org/bot{TG_TOKEN}/getChatMember?chat_id={CHANNEL_USERNAME}&user_id={user_id}"
    try:
        response = requests.get(url).json()
        if response.get("ok"):
            status = response["result"]["status"]
            if status in ["creator", "administrator", "member"]:
                return True
    except Exception:
        pass
    return False

def reply_to_users():
    if not TG_TOKEN: return
    print("🤖 Checking messages...")
    url = f"https://api.telegram.org/bot{TG_TOKEN}/getUpdates"
    try:
        response = requests.get(url).json()
        if not response.get("ok"): return

        for result in response.get("result", []):
            if "message" in result and "text" in result["message"]:
                chat_id = result["message"]["chat"]["id"]
                text = result["message"]["text"]
                user_id = result["message"]["from"]["id"]
                update_id = result["update_id"]

                if text == "/start":
                    # 1. Check if they joined the channel
                    is_member = check_membership(user_id)
                    
                    if is_member:
                        # They joined! Give the gift.
                        reply_text = AI_TOOLS_GIFT
                    else:
                        # They haven't joined. Ask them to join.
                        reply_text = f"🎁 Welcome to AI Nexus!\n\nTo get your **50 Free AI Tools**, please join our official channel first:\n\n👇 **Click here to Join:** {CHANNEL_LINK}\n\nAfter joining, send /start again to get your reward!"
                    
                    send_url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
                    requests.post(send_url, json={"chat_id": chat_id, "text": reply_text, "parse_mode": "Markdown", "disable_web_page_preview": True})
                    print(f"✅ Replied to user {user_id}")
                    
                    # Mark message as read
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
        return {"category": category_name, "title": entry.title, "link": entry.link}
    except Exception:
        return None

def post_telegram(data):
    if not TG_TOKEN or not TG_CHAT_ID: return
    post = f"{data['category']}\n\n📌 **{data['title']}**\n\n🔗 **[Click Here to Read/Use]({data['link']})**\n\n💬 *What do you think? Share your thoughts below!* 👇"
    try:
        requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage", json={"chat_id": TG_CHAT_ID, "text": post, "parse_mode": "Markdown", "disable_web_page_preview": False})
    except Exception: pass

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
    except Exception: pass

def ping_search_engines(data):
    try:
        requests.get(f"https://www.google.com/ping?sitemap={requests.utils.quote(data['link'])}", headers=HEADERS)
    except Exception: pass

if __name__ == "__main__":
    print(f"🚀 System Started at {datetime.now()}")
    reply_to_users()
    data = get_live_post()
    if data:
        print(f"📥 Posting: {data['title']}")
        post_telegram(data)
        post_telegraph(data)
        ping_search_engines(data)
        print("🎉 ALL DONE!")
