#!/data/data/com.termux/files/usr/bin/bash
mkdir -p .github/workflows data
rm -rf KHOSA-TELEGRAM-PROXY proxy scripts telegram config dashboard universal_deploy.sh auto_deploy.sh setup_all.sh

# 1. Main Bot Code (Beautiful Poster)
cat > bot.py << 'EOF'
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
EOF

# 2. GitHub Actions (Auto Poster every 3 hours)
cat > .github/workflows/poster.yml << 'EOF'
name: AI Nexus Auto Poster
on:
  schedule:
    - cron: '0 */3 * * *'  # Runs every 3 hours
  workflow_dispatch:

jobs:
  run-bot:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: pip install requests
      - name: Run Bot
        env:
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
        run: python bot.py
EOF

# 3. SEO Website (GitHub Pages)
cat > index.html << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <title>AI Nexus - Free AI Tools & Earning</title>
    <meta name="description" content="Daily Free AI Tools, Hidden Earning Methods & Tech Updates. Join our Telegram channel for daily updates.">
    <style>
        body { font-family: sans-serif; text-align: center; padding: 50px; background: #1a1a2e; color: white; }
        h1 { color: #00d2ff; }
        a { display: inline-block; padding: 15px 30px; background: #00d2ff; color: #1a1a2e; text-decoration: none; border-radius: 8px; font-weight: bold; margin-top: 20px; }
        a:hover { background: #fff; }
    </style>
</head>
<body>
    <h1>🚀 Welcome to AI Nexus</h1>
    <p>Get the best AI tools and earning methods daily.</p>
    <p>Learn how to make money online using Artificial Intelligence.</p>
    <a href="https://t.me/AINexusH">👉 Join Our Telegram Channel 👈</a>
</body>
</html>
EOF

echo "requests" > requirements.txt

echo "✅ AI Nexus System generated successfully!"
