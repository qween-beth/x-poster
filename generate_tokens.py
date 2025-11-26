# generate_tokens.py — RUN THIS ONCE ONLY
from requests_oauthlib import OAuth1Session
import os
from dotenv import set_key

consumer_key = os.getenv("CONSUMER_KEY") or input("Enter your API Key (Consumer Key): ").strip()
consumer_secret = os.getenv("CONSUMER_SECRET") or input("Enter your API Secret (Consumer Secret): ").strip()

# Must have "Read + Write" + OAuth 1.0a enabled in your app settings!
request_token_url = "https://api.twitter.com/oauth/request_token?oauth_callback=oob&x_auth_access_type=write"
oauth = OAuth1Session(consumer_key, client_secret=consumer_secret)

try:
    fetch_response = oauth.fetch_request_token(request_token_url)
except Exception as e:
    print("Failed — probably wrong keys or permissions not set to Read + Write")
    exit()

resource_owner_key = fetch_response.get('oauth_token')
resource_owner_secret = fetch_response.get('oauth_token_secret')

authorization_url = oauth.authorization_url('https://api.twitter.com/oauth/authorize')
print(f"\nGo here → {authorization_url}")
print("Log in → Click Authorize app → Copy the PIN")

verifier = input("\nPaste the PIN here: ").strip()

oauth = OAuth1Session(
    consumer_key,
    client_secret=consumer_secret,
    resource_owner_key=resource_owner_key,
    resource_owner_secret=resource_owner_secret,
    verifier=verifier,
)

oauth_tokens = oauth.fetch_access_token('https://api.twitter.com/oauth/access_token')

access_token = oauth_tokens['oauth_token']
access_token_secret = oauth_tokens['oauth_token_secret']

# Save everything to .env
set_key(".env", "API_KEY", consumer_key)
set_key(".env", "API_SECRET", consumer_secret)
set_key(".env", "ACCESS_TOKEN", access_token)
set_key(".env", "ACCESS_TOKEN_SECRET", access_token_secret)
set_key(".env", "BEARER_TOKEN", "")  # Not needed for posting, but can leave empty

print("\nSUCCESS! Tokens saved to .env")
print("You can now run your main auto-poster — it will work perfectly.")