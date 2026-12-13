#!/bin/bash
echo "🔄 Updating MTProxy Docker image..."
docker-compose -f /opt/khosa/docker-compose.yml build
docker-compose -f /opt/khosa/docker-compose.yml up -d
