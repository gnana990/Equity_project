# KiteConnect API Configuration
# Replace these values with your actual KiteConnect API credentials

# Your KiteConnect API Key
KITE_API_KEY = "tmp23p1tsmywqb5s"

# Your KiteConnect API Secret
KITE_API_SECRET = "d1lkd7orpowxrdm4ff6l4fnctp0cjmh9"

# Access Token (you'll get this after login)
KITE_ACCESS_TOKEN = "yi4cZe39bxvsTdQhY2ZRM7dMuerQYgLe"

# Login URL for KiteConnect
KITE_LOGIN_URL = "https://kite.trade/connect/login"

# Redirect URL after login
KITE_REDIRECT_URL = "http://localhost:5000/kite/callback"

# Request Token (you'll get this from the redirect URL)
KITE_REQUEST_TOKEN = "your_request_token_here"

# Example usage:
# from kiteconnect import KiteConnect
# kite = KiteConnect(api_key=KITE_API_KEY)
# kite.set_access_token(KITE_ACCESS_TOKEN)

# Common NSE symbols for options trading
NSE_SYMBOLS_FOR_OPTIONS = [
    "NIFTY", "BANKNIFTY", "FINNIFTY", "MIDCPNIFTY",
    "RELIANCE", "TCS", "HDFC", "INFY", "ICICIBANK",
    "HINDUNILVR", "ITC", "SBIN", "BHARTIARTL", "AXISBANK"
]

# Lot sizes for different symbols
LOT_SIZES = {
    "NIFTY": 50,        # Updated to match your example
    "BANKNIFTY": 25,
    "FINNIFTY": 40,
    "MIDCPNIFTY": 75,
    "RELIANCE": 250,
    "TCS": 100,
    "HDFC": 100,
    "INFY": 100,
    "ICICIBANK": 100,
    "HINDUNILVR": 100,
    "ITC": 100,
    "SBIN": 100,
    "BHARTIARTL": 100,
    "AXISBANK": 100
}

# Default lot size for unknown symbols
DEFAULT_LOT_SIZE = 100

# Expiry date formats
EXPIRY_FORMATS = {
    "NIFTY": "%d%b%y",      # 28AUG25
    "BANKNIFTY": "%d%b%y",  # 28AUG25
    "FINNIFTY": "%d%b%y",   # 28AUG25
    "DEFAULT": "%d%b%y"     # Default format
}

# Example KiteConnect expiry date handling:
# def get_expiry_dates_kiteconnect(symbol):
#     kite = KiteConnect(api_key=KITE_API_KEY)
#     kite.set_access_token(KITE_ACCESS_TOKEN)
#     
#     # Get instruments for NFO
#     instruments = kite.instruments("NFO")
#     
#     # Filter for the specific symbol
#     symbol_instruments = [inst for inst in instruments if inst['name'] == symbol]
#     
#     # Extract unique expiry dates
#     expiry_dates = list(set([inst['expiry'] for inst in symbol_instruments]))
#     expiry_dates.sort()  # Sort by date
#     
#     # Format dates
#     formatted_dates = []
#     for date in expiry_dates:
#         if date:
#             formatted_date = date.strftime(EXPIRY_FORMATS.get(symbol, EXPIRY_FORMATS["DEFAULT"]))
#             formatted_dates.append(formatted_date.upper())
#     
#     return formatted_dates 