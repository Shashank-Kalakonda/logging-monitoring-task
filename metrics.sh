#!/bin/bash

echo "===== SYSTEM METRICS =====" >> metrics.log
date >> metrics.log

echo "CPU USAGE:" >> metrics.log
top -bn1 | head -5 >> metrics.log

echo "" >> metrics.log

echo "MEMORY USAGE:" >> metrics.log
free -h >> metrics.log

echo "" >> metrics.log

echo "DISK USAGE:" >> metrics.log
df -h >> metrics.log

echo "---------------------------------" >> metrics.log
