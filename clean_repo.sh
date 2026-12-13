#!/bin/bash
# Delete old files
rm -f .env.example package.json package-lock.json setup_ai_nexus.sh setup_all.sh universal_deploy.sh auto_deploy.sh

# Create a new README.md for AI Nexus
cat > README.md << 'README_EOF'
# AI Nexus Auto Poster 🤖

An automated Telegram poster system built to run 24/7 for free using GitHub Actions.

## Features
- Automatically posts AI tools and earning methods to your Telegram channel every 3 hours.
- Includes a static landing page (`index.html`) for SEO and traffic generation.
- Completely free to host using GitHub Actions.

## Setup Instructions
1. Go to **Settings** > **Secrets and variables** > **Actions**.
2. Add `TELEGRAM_TOKEN` (Your Bot token from Father).
3. Add `TELEGRAM_CHAT_ID` (Your channel username, e.g., `@AINexusH`).
4. Go to **Actions** tab, select "AI Nexus Auto Poster", and click "Run workflow".
README_EOF

# Update .gitignore
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
.env

# OS
.DS_Store
EOF

echo "✅ Repository cleaned and updated!"
