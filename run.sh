#!/bin/bash
# SpyAdmin Entry Point

echo -e "\033[1;34m▄▀▀ █▀▄ █░█\033[0m"
echo -e "\033[1;35m░▀▄ █▄█ ▀▄▀\033[0m"
echo -e "\033[1;36m▀▀░ ▀░░ ░▀░\033[0m"

echo "[*] Initializing Abliterated Core..."
sleep 1

if command -v python3 &> /dev/null; then
    echo "[*] Python3 found. Checking dependencies..."
    pip install requests colorama --quiet
else
    echo "[!] Python3 not found. Install it first!"
    exit 1
fi

echo "[*] Launching spyadmin_core.py..."
python3 spyadmin_core.py