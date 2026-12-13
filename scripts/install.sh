#!/bin/bash
# Install Docker and setup UFW
sudo apt-get update && sudo apt-get install -y docker.io docker-compose ufw
sudo systemctl enable --now docker
sudo ufw allow 22/tcp
sudo ufw allow 443/tcp
sudo ufw --force enable
mkdir -p /opt/khosa
echo "✅ VPS Setup Complete"
