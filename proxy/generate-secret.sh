#!/bin/bash
DOMAIN=${1:-www.cloudflare.com}
HEX_DOMAIN=$(echo -n "$DOMAIN" | xxd -ps)
SECRET=$(openssl rand -hex 16)
echo "ee${SECRET}${HEX_DOMAIN}"
