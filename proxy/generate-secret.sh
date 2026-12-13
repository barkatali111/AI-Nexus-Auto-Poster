#!/bin/bash
DOMAIN=${1:-www.cloudflare.com}
HEX_DOMAIN=$(node -e "process.stdout.write(Buffer.from('$DOMAIN').toString('hex'))")
SECRET=$(node -e "process.stdout.write(require('crypto').randomBytes(16).toString('hex'))")
echo "ee${SECRET}${HEX_DOMAIN}"
