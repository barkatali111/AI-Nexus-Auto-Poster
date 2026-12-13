#!/bin/bash
if [ -z "$1" ]; then
  echo "Usage: ./scripts/deploy.sh [singapore|usa|canada|all]"
  exit 1
fi

source .env

deploy_country() {
  COUNTRY=$1
  if [ "$COUNTRY" == "singapore" ]; then PREFIX="SG"; 
  elif [ "$COUNTRY" == "usa" ]; then PREFIX="US"; 
  elif [ "$COUNTRY" == "canada" ]; then PREFIX="CA"; 
  else echo "Invalid country"; return; fi

  HOST_VAR="${PREFIX}_HOST"
  USER_VAR="${PREFIX}_USER"
  SECRET_VAR="${PREFIX}_SECRET"
  PORT_VAR="${PREFIX}_PROXY_PORT"

  HOST=${!HOST_VAR}
  USER=${!USER_VAR:-root}
  SECRET=${!SECRET_VAR}
  PORT=${!PORT_VAR:-443}

  if [[ -z "$HOST" || "$HOST" == "YOUR_"* ]]; then
    echo "❌ Please set $HOST_VAR in .env file first."
    return
  fi

  echo "🚀 Deploying to $COUNTRY ($HOST)..."
  
  # Install Docker and create directory
  ssh -o StrictHostKeyChecking=no $USER@$HOST "apt-get update && apt-get install -y docker.io docker-compose && systemctl start docker && mkdir -p /opt/khosa"

  # Copy files
  scp proxy/Dockerfile proxy/docker-compose.yml $USER@$HOST:/opt/khosa/

  # Run proxy
  ssh $USER@$HOST "cd /opt/khosa && echo 'PROXY_PORT=$PORT' > .env && echo 'SECRET=$SECRET' >> .env && docker-compose up -d --build"

  echo "✅ $COUNTRY Deployed Successfully!"
}

if [ "$1" == "all" ]; then
  deploy_country "singapore"
  deploy_country "usa"
  deploy_country "canada"
else
  deploy_country "$1"
fi
