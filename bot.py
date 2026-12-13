import os, requests, random
from datetime import datetime

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

POSTS = [
    "🚀 **AI Tool of the Day**\n\n🤖 **Name:** Midjourney\n💡 **Use:** Create stunning, high-quality images using just text.\n💰 **Earning:** Sell these AI images on Fiverr or Upwork.\n\n👇 **Join** @AINexusH for more!",
    "💸 **Hidden Earning Method**\n\n💡 **Method:** Use ChatGPT to write SEO articles.\n💰 **Platform:** Freelancer.com\n📈 **Income:** $10 - $50 per article.\n\n👇 **Join** @AINexusH for daily tips!",
    "🔥 **Free AI Website**\n\n🌐 **Website:** Leonardo.ai\n💡 **Use:** Generate 3D characters and game assets for free.\n💰 **Earning:** Sell game assets on Unity Asset Store.\n\n👇 **Join** @AINexusH for more!",
    "📱 **Tech News Update**\n\n🚀 OpenAI just released a new update for ChatGPT-4o.\n💡 You can now use it for free to analyze images and generate code.\n\n👇 **Stay updated with** @AINexusH!",
    "💼 **Work From Home Tip**\n\n💡 **Skill:** AI Prompt Engineering\n💰 **Where to learn:** Free YouTube tutorials.\n📈 **Jobs:** Search 'Prompt Engineer' on LinkedIn.\n\n👇 **Join** @AINexusH for more!",
    "🎨 **Design AI Tool**\n\n🤖 **Name:** Canva AI\n💡 **Use:** Create professional logos and social media posts in seconds.\n💰 **Earning:** Offer logo design services to local businesses.\n\n👇 **Join** @AINexusH!"
]

def send_post():
    post = random.choice(POSTS)
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID, 
        "text": post, 
        "parse_mode": "Markdown",
        "disable_web_page_preview": True
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        print(f"✅ Posted successfully at {datetime.now()}")
    else:
        print(f"❌ Failed: {response.text}")

if __name__ == "__main__":
    send_post()
