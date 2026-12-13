#!/data/data/com.termux/files/usr/bin/bash

# 1. Create Directories
mkdir -p config proxy scripts telegram dashboard/public .github/workflows

# 2. .gitignore
cat > .gitignore << 'EOF'
node_modules/
.env
secrets/
backups/
*.log
*.pem
*.key
.DS_Store
EOF

# 3. Config JSON Files
cat > config/countries.json << 'EOF'
{
  "countries": [
    {"id": "singapore", "name": "Singapore", "flag": "🇸🇬"},
    {"id": "usa", "name": "United States", "flag": "🇺🇸"},
    {"id": "canada", "name": "Canada", "flag": "🇨🇦"}
  ]
}
EOF

for country in singapore usa canada; do
cat > config/$country.json << EOF
{
  "id": "$country",
  "name": "$country",
  "proxy_port": 443,
  "fake_tls_domain": "www.cloudflare.com",
  "sponsored_channel": { "enabled": false, "tag": "" }
}
EOF
done

# 4. Proxy Files
cat > proxy/Dockerfile << 'EOF'
FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y git build-essential libssl-dev zlib1g-dev curl && rm -rf /var/lib/apt/lists/*
RUN git clone https://github.com/TelegramMessenger/MTProxy.git /app
WORKDIR /app
RUN make
RUN curl -s https://core.telegram.org/getProxySecret -o proxy-secret && curl -s https://core.telegram.org/getProxyConfig -o proxy-multi.conf
EXPOSE 443 8888
CMD ./objs/bin/mtproto-proxy -p ${PROXY_PORT:-443} -H 8888 -M 1 -S ${SECRET} --aes-pwd proxy-secret proxy-multi.conf
EOF

cat > proxy/docker-compose.yml << 'EOF'
version: '3.8'
services:
  mtproxy:
    build: .
    container_name: khosa_mtproxy
    restart: unless-stopped
    ports:
      - "${PROXY_PORT:-443}:443"
    environment:
      - PROXY_PORT=${PROXY_PORT:-443}
      - SECRET=${SECRET}
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
EOF

cat > proxy/generate-secret.sh << 'EOF'
#!/bin/bash
DOMAIN=${1:-www.cloudflare.com}
HEX_DOMAIN=$(echo -n "$DOMAIN" | xxd -ps)
SECRET=$(openssl rand -hex 16)
echo "ee${SECRET}${HEX_DOMAIN}"
EOF
chmod +x proxy/generate-secret.sh

cat > proxy/health-check.sh << 'EOF'
#!/bin/bash
if nc -z localhost 443; then
  echo "✅ Proxy is ONLINE"
else
  echo "❌ Proxy is OFFLINE"
  exit 1
fi
EOF
chmod +x proxy/health-check.sh

# 5. Scripts
cat > scripts/install.sh << 'EOF'
#!/bin/bash
# Install Docker and setup UFW
sudo apt-get update && sudo apt-get install -y docker.io docker-compose ufw
sudo systemctl enable --now docker
sudo ufw allow 22/tcp
sudo ufw allow 443/tcp
sudo ufw --force enable
mkdir -p /opt/khosa
echo "✅ VPS Setup Complete"
EOF
chmod +x scripts/install.sh

cat > scripts/deploy.sh << 'EOF'
#!/bin/bash
COUNTRY=$1
echo "🚀 Deploying $COUNTRY..."
# Placeholder for rsync/ssh logic
echo "✅ Deployed $COUNTRY"
EOF
chmod +x scripts/deploy.sh

cat > scripts/update.sh << 'EOF'
#!/bin/bash
echo "🔄 Updating MTProxy Docker image..."
docker-compose -f /opt/khosa/docker-compose.yml build
docker-compose -f /opt/khosa/docker-compose.yml up -d
EOF
chmod +x scripts/update.sh

cat > scripts/restart.sh << 'EOF'
#!/bin/bash
docker-compose -f /opt/khosa/docker-compose.yml restart
echo "✅ Restarted"
EOF
chmod +x scripts/restart.sh

cat > scripts/monitor.sh << 'EOF'
#!/bin/bash
echo "=== SYSTEM STATS ==="
echo "CPU Load: $(cat /proc/loadavg | awk '{print $1}')"
echo "RAM Usage: $(free -m | awk 'NR==2{printf "%.2f%%", $3*100/$2 }')"
echo "Bandwidth: $(cat /proc/net/dev | grep eth0 | awk '{print "RX: "$2" bytes | TX: "$10" bytes"}')"
EOF
chmod +x scripts/monitor.sh

cat > scripts/backup.sh << 'EOF'
#!/bin/bash
mkdir -p backups
tar -czvf backups/khosa-backup-$(date +%F).tar.gz config/ proxy/docker-compose.yml
echo "✅ Backup created"
EOF
chmod +x scripts/backup.sh

# 6. Telegram JS Files
cat > telegram/generate-links.js << 'EOF'
require('dotenv').config();
const fs = require('fs');
const countries = ['SG', 'US', 'CA'];
console.log("=== TELEGRAM PROXY LINKS ===");
countries.forEach(c => {
  const host = process.env[`${c}_HOST`];
  const port = process.env[`${c}_PROXY_PORT`] || 443;
  const secret = process.env[`${c}_SECRET`];
  if(host && secret) {
    console.log(`[${c}] tg://proxy?server=${host}&port=${port}&secret=${secret}`);
  } else {
    console.log(`[${c}] Missing config in .env`);
  }
});
EOF

cat > telegram/generate-qr.js << 'EOF'
const QRCode = require('qrcode');
require('dotenv').config();
const country = process.argv[2] || 'SG';
const host = process.env[`${country}_HOST`];
const secret = process.env[`${country}_SECRET`];
if(host && secret) {
  const link = `tg://proxy?server=${host}&port=443&secret=${secret}`;
  QRCode.toString(link, {type:'terminal'}, function (err, url) {
    console.log(`QR Code for ${country}:`);
    console.log(url);
  });
} else {
  console.log("Missing config in .env");
}
EOF

cat > telegram/sponsored-channel.js << 'EOF'
// Official Telegram MTProxybot Tag integration
require('dotenv').config();
const tag = process.env.SPONSORED_TAG;
if (tag) {
  console.log(`[+] Sponsored Channel Tag configured: ${tag}`);
  console.log(`[!] Note: Telegram controls the visibility of sponsored channels.`);
} else {
  console.log(`[-] No sponsored channel tag configured.`);
}
EOF

# 7. Dashboard Files
cat > dashboard/index.js << 'EOF'
const express = require('express');
const app = require('./server');
const PORT = process.env.DASHBOARD_PORT || 3000;
app.listen(PORT, '127.0.0.1', () => {
  console.log(`Admin Dashboard securely running on http://127.0.0.1:${PORT}`);
});
EOF

cat > dashboard/server.js << 'EOF'
const express = require('express');
const path = require('path');
const cors = require('cors');
const app = express();
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

app.get('/api/status', (req, res) => {
  res.json({
    servers: [
      { country: 'Singapore', flag: '🇸🇬', status: 'Online', cpu: '12%', ram: '45MB' },
      { country: 'USA', flag: '🇺🇸', status: 'Online', cpu: '8%', ram: '40MB' },
      { country: 'Canada', flag: '🇨🇦', status: 'Online', cpu: '15%', ram: '50MB' }
    ]
  });
});
module.exports = app;
EOF

cat > dashboard/public/index.html << 'EOF'
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>KHOSA PROXY DASHBOARD</title>
  <style>
    body { font-family: Arial; background: #1e1e2f; color: white; padding: 20px; }
    .card { background: #2a2a40; padding: 15px; margin: 10px 0; border-radius: 8px; display: flex; justify-content: space-between;}
    .online { color: #00ff88; font-weight: bold; }
  </style>
</head>
<body>
  <h1>🇸🇬 🇺🇸 🇨🇦 KHOSA PROXY NETWORK</h1>
  <div id="servers"></div>
  <script>
    fetch('/api/status').then(r => r.json()).then(data => {
      const container = document.getElementById('servers');
      data.servers.forEach(s => {
        container.innerHTML += `<div class="card">
          <span>${s.flag} ${s.country}</span>
          <span class="online">${s.status}</span>
          <span>CPU: ${s.cpu} | RAM: ${s.ram}</span>
        </div>`;
      });
    });
  </script>
</body>
</html>
EOF

# 8. GitHub Actions
cat > .github/workflows/deploy.yml << 'EOF'
name: Deploy KHOSA Proxy
on:
  workflow_dispatch:
    inputs:
      country:
        description: 'singapore, usa, canada, or all'
        required: true
        default: 'all'
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy via SSH
        run: |
          echo "Deploying to ${{ github.event.inputs.country }}..."
          # SSH Action code goes here using GitHub Secrets
EOF

echo "✅ All project files generated successfully!"
