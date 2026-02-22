import requests
import json

def create_telegraph_account():
    """Create a Telegraph account and get access token."""
    
    # API endpoint for creating account
    url = "https://api.telegra.ph/createAccount"
    
    # Account details
    data = {
        'short_name': 'TorrentSearchBot',  # Required - your bot's short name
        'author_name': 'Torrent Search Bot',  # Optional - author name
        'author_url': 'https://t.me/your_bot_username'  # Optional - author URL
    }
    
    try:
        response = requests.post(url, data=data)
        if response.status_code == 200:
            result = response.json()
            if result['ok']:
                print("✅ Account created successfully!")
                print(f"📝 Access Token: {result['result']['access_token']}")
                print(f"📝 Auth URL: {result['result']['auth_url']}")
                print(f"👤 Author Name: {result['result']['author_name']}")
                return result['result']['access_token']
            else:
                print(f"❌ Error: {result['error']}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    return None

if __name__ == "__main__":
    token = create_telegraph_account()
    if token:
        print("\n📌 Add this token to your .env file:")
        print(f"TELEGRAPH_TOKEN={token}")