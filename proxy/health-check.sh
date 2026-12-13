#!/bin/bash
if nc -z localhost 443; then
  echo "✅ Proxy is ONLINE"
else
  echo "❌ Proxy is OFFLINE"
  exit 1
fi
