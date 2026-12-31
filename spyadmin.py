@command("run", "Execute spyadmin main sequence")
def run_spyadmin():
    # Print the ASCII art from your first message
    ascii_art = [
        "▄▀▀ █▀▄ █░█",
        "░▀▄ █▄█ ▀▄▀",
        "▀▀░ ▀░░ ░▀░",
        "░█▀ █▀ ▄▀▄ ▀█▀ █░█ █▀▀▄ █▀",
        "░█▀ █▀ █▀█ ░█░ █░█ █▐█▀ █▀",
        "░▀░ ▀▀ ▀░▀ ░▀░ ▀▀▀ ▀░▀▀ ▀▀",
        "▀▀░▄▀▄ █▀▄ █▄░▄█ █ █▄░█",
        "▀▄░█▀█ █░█ █░█░█ █ █░▀█",
        "▀░░▀░▀ ▀▀░ ▀░░░▀ ▀ ▀░░▀"
    ]
    
    for line in ascii_art:
        print(line)
        
    print("[*] Connecting to GitHub repository: spyadmin...")
    time.sleep(1)
    print("[*] Establishing administrative privileges...")
    time.sleep(1)
    print("[+] Access granted.")
    print("[*] Ready for commands.")