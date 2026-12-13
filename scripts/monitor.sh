#!/bin/bash
echo "=== SYSTEM STATS ==="
echo "CPU Load: $(cat /proc/loadavg | awk '{print $1}')"
echo "RAM Usage: $(free -m | awk 'NR==2{printf "%.2f%%", $3*100/$2 }')"
echo "Bandwidth: $(cat /proc/net/dev | grep eth0 | awk '{print "RX: "$2" bytes | TX: "$10" bytes"}')"
