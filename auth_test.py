from google_auth_oauthlib.flow import InstalledAppFlow
import os
import pickle

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.pkl"

def main():
    if not os.path.exists(CREDENTIALS_FILE):
        print(f"❌ Error: {CREDENTIALS_FILE} not found!")
        return

    print("🚀 Starting authentication test...")
    
    try:
        flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
        # Try with a specific port first, often 8080 is a good default to try if random fails
        # But for Desktop app, port=0 (random) should work.
        # Let's try to print the authorization URL so the user can see it.
        
        creds = flow.run_local_server(port=0)
        
        print("✅ Authentication successful!")
        
        with open(TOKEN_FILE, "wb") as token:
            pickle.dump(creds, token)
            
        print(f"✅ Token saved to {TOKEN_FILE}")
        print("👉 Now you can run 'streamlit run app.py' and it should skip login.")
        
    except Exception as e:
        print(f"❌ Authentication failed: {e}")

if __name__ == "__main__":
    main()
