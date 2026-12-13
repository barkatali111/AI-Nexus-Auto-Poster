#!/bin/bash
mkdir -p backups
tar -czvf backups/khosa-backup-$(date +%F).tar.gz config/ proxy/docker-compose.yml
echo "✅ Backup created"
