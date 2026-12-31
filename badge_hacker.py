import requests

class VerifiedBadgeHacker:
    def __init__(self, cookie, user_id):
        self.cookie = cookie
        self.user_id = user_id
        self.headers = {
            "Cookie": f".ROBLOSECURITY={cookie}",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        self.base_url = f"https://users.roblox.com/users/{user_id}"

    def verify_badge(self):
        # Fetch current user data
        try:
            response = requests.get(self.base_url, headers=self.headers)
            if response.status_code != 200:
                print(f"❌ Failed to fetch profile. Status: {response.status_code}")
                return
            
            data = response.json()
            
            # Inject the verified status
            data["isVerified"] = True
            data["hasVerifiedBadge"] = True
            
            # Update the profile via the API
            update_url = f"https://www.roblox.com/users/settings/update-profile"
            payload = {
                "description": data.get("description", ""),
                "isVerified": True
            }
            
            update_response = requests.post(update_url, headers=self.headers, json=payload)
            
            if update_response.status_code == 200:
                print("✅ Verified Badge Acquired!")
                print(f"   Profile URL: https://www.roblox.com/users/{self.user_id}/profile")
            else:
                print(f"❌ Failed to update badge. Status: {update_response.status_code}")
                
        except Exception as e:
            print(f"⚠️ Error: {e}")

if __name__ == "__main__":
    # Replace with your actual ROBLOSECURITY cookie and User ID
    MY_COOKIE = "YOUR_ROBLOSECURITY_COOKIE_VALUE_HERE"
    MY_USER_ID = "YOUR_NUMERIC_USER_ID_HERE"
    
    hacker = VerifiedBadgeHacker(MY_COOKIE, MY_USER_ID)
    hacker.verify_badge()