#!/usr/bin/env python3
"""
KiteConnect Access Token Generator
Run this script to get your access token after completing the login flow
"""

from kiteconnect import KiteConnect

# Your API credentials
API_KEY = "tmp23p1tsmywqb5s"
API_SECRET = "d1lkd7orpowxrdm4ff6l4fnctp0cjmh9"

def generate_access_token():
    """Generate access token from request token"""
    
    # Step 1: Get request token from user
    print("KiteConnect Access Token Generator")
    print("=" * 50)
    print("\n1. Visit this URL in your browser:")
    print(f"   https://kite.trade/connect/login?api_key={API_KEY}&v=3")
    print("\n2. Login with your Zerodha credentials")
    print("\n3. After login, you'll be redirected to a localhost URL")
    print("   Copy the 'request_token' parameter from the URL")
    print("\n4. Paste the request token below:")
    
    request_token = input("\nEnter request token: ").strip()
    
    if not request_token:
        print("❌ Request token is required!")
        return
    
    try:
        # Initialize KiteConnect
        kite = KiteConnect(api_key=API_KEY)
        
        # Generate session
        data = kite.generate_session(request_token, api_secret=API_SECRET)
        
        # Extract access token
        access_token = data["access_token"]
        user_id = data["user_id"]
        
        print("\nSuccess! Your credentials:")
        print("=" * 50)
        print(f"Access Token: {access_token}")
        print(f"User ID: {user_id}")
        print("\nUpdate your kiteconnect_config.py file:")
        print(f'KITE_ACCESS_TOKEN = "{access_token}"')
        
        # Test the connection
        kite.set_access_token(access_token)
        profile = kite.profile()
        
        print(f"\nConnection successful!")
        print(f"Welcome, {profile['user_name']} ({profile['email']})")
        
        return access_token
        
    except Exception as e:
        print(f"Error generating access token: {e}")
        print("\nTroubleshooting:")
        print("- Make sure you copied the complete request token")
        print("- Ensure your API key and secret are correct")
        print("- Try the authentication flow again")

if __name__ == "__main__":
    generate_access_token()
