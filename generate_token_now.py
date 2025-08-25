#!/usr/bin/env python3
"""
Generate access token with the request token from callback URL
"""

from kiteconnect import KiteConnect

# Your API credentials
API_KEY = "tmp23p1tsmywqb5s"
API_SECRET = "d1lkd7orpowxrdm4ff6l4fnctp0cjmh9"
REQUEST_TOKEN = "EvblZXzZ6CKDw6f0nuLcIANQuoh6NrHP"

def generate_access_token():
    """Generate access token from request token"""
    
    try:
        print("Generating access token...")
        print("=" * 40)
        
        # Initialize KiteConnect
        kite = KiteConnect(api_key=API_KEY)
        
        # Generate session
        data = kite.generate_session(REQUEST_TOKEN, api_secret=API_SECRET)
        
        # Extract access token
        access_token = data["access_token"]
        user_id = data["user_id"]
        
        print("SUCCESS! Your credentials:")
        print("=" * 40)
        print(f"Access Token: {access_token}")
        print(f"User ID: {user_id}")
        print()
        print("Copy this line to your kiteconnect_config.py:")
        print(f'KITE_ACCESS_TOKEN = "{access_token}"')
        
        # Test the connection
        kite.set_access_token(access_token)
        profile = kite.profile()
        
        print()
        print("Connection test successful!")
        print(f"Welcome, {profile['user_name']} ({profile['email']})")
        
        return access_token
        
    except Exception as e:
        print(f"Error generating access token: {e}")
        return None

if __name__ == "__main__":
    token = generate_access_token()
    if token:
        print("\nNext steps:")
        print("1. Copy the access token to kiteconnect_config.py")
        print("2. Your project is ready to fetch live data!")
    else:
        print("\nFailed to generate token. Please check your credentials.")
