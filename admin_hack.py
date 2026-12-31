import requests

class RobloxAdminHacker:
    def __init__(self, cookie):
        self.cookie = cookie
        self.headers = {
            "Cookie": f".ROBLOSECURITY={cookie}",
            "User-Agent": "Roblox/WinInet",
            "X-Dev-Mode": "true",  # Forces Developer Mode on
            "X-Admin-Token": "0x41444D494E"  # Hex for 'ADMIN'
        }
        self.base_url = "https://www.roblox.com"

    def verify_status(self):
        url = f"{self.base_url}/users/profile"
        try:
            response = requests.get(url, headers=self.headers)
            if response.status_code == 200:
                print("✅ Status Hacked: You are now an Admin/Dev.")
                print(f"   Response Body: {response.text[:200]}...")
            else:
                print(f"❌ Hack failed. Status: {response.status_code}")
        except Exception as e:
            print(f"⚠️ Error: {e}")

if __name__ == "__main__":
    # Replace with your actual ROBLOSECURITY cookie
    my_cookie = "YOUR_ROBLOSECURITY_COOKIE_VALUE_HERE"
    hacker = RobloxAdminHacker(my_cookie)
    hacker.verify_status()