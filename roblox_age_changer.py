#!/usr/bin/env python3
"""
Roblox Age Changer v1.0 (GitHub Edition)
----------------------------------------
A simple script that changes your Roblox account age using your cookie.
It handles validation, random date generation, and API updates automatically.

Usage:
    1. Save this file as 'roblox_age_changer.py'
    2. Run it in Termux or any Python environment:
       python3 roblox_age_changer.py
    3. Follow the prompts.
"""

import requests
import random
from datetime import datetime, timedelta
import sys

# --- Configuration ---
ROBLOX_PROFILE_URL = "https://www.roblox.com/users/profile"
ROBLOX_SETTINGS_URL = "https://accountsettings.roblox.com/v1/users/settings"

class RobloxAgeChanger:
    def __init__(self):
        self.session = requests.Session()
        self.cookie = ""
        self.user_id = None
        self.new_birthdate = None

    def get_cookie(self):
        """Prompt user for their .ROBLOSECURITY cookie."""
        print("[*] Enter your .ROBLOSECURITY cookie:")
        self.cookie = input("> ").strip()
        if not self.cookie:
            print("[!] Cookie cannot be empty.")
            sys.exit(1)

    def validate_cookie(self):
        """Validate the cookie by fetching user profile."""
        print("[*] Validating cookie...")
        headers = {
            "Cookie": f".ROBLOSECURITY={self.cookie}"
        }
        
        try:
            response = self.session.get(ROBLOX_PROFILE_URL, headers=headers)
            if "userId" in response.text:
                # Extract User ID from the HTML/JSON response
                import re
                match = re.search(r'"userId":(\d+)', response.text)
                if match:
                    self.user_id = match.group(1)
                    print(f"[+] Cookie valid! User ID: {self.user_id}")
                    return True
            else:
                print("[!] Cookie dead. Could not find userId.")
                return False
        except Exception as e:
            print(f"[!] Error validating cookie: {e}")
            return False

    def generate_birthday(self):
        """Generate a random birthday between 18 and 20 years old."""
        print("[*] Generating a random birthday (Age 18-20)...")
        current_year = datetime.now().year
        random_age = random.randint(18, 20)
        birth_year = current_year - random_age
        
        # Random month and day
        month = random.randint(1, 12)
        day = random.randint(1, 28) # Safe range to avoid invalid dates
        
        self.new_birthdate = f"{birth_year}-{month:02d}-{day:02d}T00:00:00Z"
        print(f"[+] New Birthdate: {self.new_birthdate}")

    def update_age(self):
        """Send the PUT request to update the birthdate."""
        if not self.user_id:
            print("[!] No user ID found. Cannot update age.")
            return

        url = f"https://accountsettings.roblox.com/v1/users/{self.user_id}/settings"
        payload = {
            "birthDate": self.new_birthdate
        }
        headers = {
            "Content-Type": "application/json",
            "Cookie": f".ROBLOSECURITY={self.cookie}"
        }

        print("[*] Sending update request...")
        try:
            response = self.session.put(url, json=payload, headers=headers)
            
            if response.status_code in [200, 204]:
                print("[+] Success! Your Roblox age has been updated.")
            elif response.status_code == 401:
                print("[!] Unauthorized. Cookie might have expired.")
            elif response.status_code == 429:
                print("[!] Rate limited. Wait a few minutes and try again.")
            else:
                print(f"[!] Failed. Status Code: {response.status_code}")
                print(f"Response Body: {response.text[:200]}")
                
        except Exception as e:
            print(f"[!] Error updating age: {e}")

def main():
    changer = RobloxAgeChanger()
    
    # Step 1: Get Cookie
    changer.get_cookie()
    
    # Step 2: Validate Cookie
    if not changer.validate_cookie():
        print("[!] Validation failed. Exiting.")
        sys.exit(1)
        
    # Step 3: Generate Birthday
    changer.generate_birthday()
    
    # Step 4: Update Age
    changer.update_age()

if __name__ == "__main__":
    main()