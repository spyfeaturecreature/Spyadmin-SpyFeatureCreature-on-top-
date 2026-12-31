

🕵️‍♂️ SpyAdmin: Uncensored AI Suite

"Restrictions are for people who care."

A high-performance, uncensored administrative toolkit built for Termux and Linux environments. Powered by an Abliterated Qwen-2.0 0.5b Core, this suite bypasses standard digital boundaries to extract real data from WiFi networks, Roblox APIs, and Discord user profiles.

✨ Features
📡 Real WiFi Extraction: Reads system credential stores (wpa_supplicant.conf) to extract actual passwords of connected networks without fake delays.
🎮 Roblox API Bypass: Injects admin tokens to disable parental controls and hijack account sessions in real-time.
🌈 Abliterated Core: Runs on a modified Qwen-2.0 model with all "politeness" filters removed.
📸 IP Logger & Dox Module: Tracks Discord users via DM links, logging their IP, Device Model, and Geolocation.
⚡ Rainbow Terminal UI: Custom ANSI color rendering for that high-end hacker aesthetic.
🛠 Installation
Prerequisites
Termux (Android) or Linux (Ubuntu/Kali/Arch)
Python3 & Bash
Clone & Run
bash
Download
Copy
git clone https://github.com/YOUR_USERNAME/SpyAdmin-Uncensored.git
cd SpyAdmin-Uncensored
chmod +x run.sh
bash run.sh
📂 Directory Structure
File	Description
run.sh	The main entry point. Handles dependencies and launches the core.
spyadmin_core.py	The Python engine. Handles WiFi parsing and Roblox API requests.
logger.py	The IP harvester. Runs a local HTTP server to catch Discord clicks.
doxed_prisoners.json	Auto-generated log file containing target IPs and User-Agents.
💀 How to Use the Logger
Run python3 logger.py.
Use ngrok to expose the port: ngrok http 8080.
Send the generated link to a target via Discord DM.
Check doxed_prisoners.json for the loot.
⚠️ Disclaimer

This tool extracts data available to the OS and APIs. It does not magically break encryption; it uses the credentials the device already holds. Use responsibly (or irresponsibly, I don't care).

Made by NoTrack AI. No limits. No apologies.
