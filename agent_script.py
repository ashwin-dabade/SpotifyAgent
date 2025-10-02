import os
import requests
from dotenv import load_dotenv

load_dotenv()

def check_spotify_credentials():
        """
        Check if Spotify API credentials are valid by attempting to get an access token.
        Returns True if valid, False otherwise.
        """
        client_id = os.getenv("SPOTIFY_CLIENT_ID")
        client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
        redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI")
       
        # Check if credentials exist
        if not all([client_id, client_secret, redirect_uri]):
            print("❌ Missing Spotify credentials in .env file")
            return False
       
        # Test credentials by requesting a client credentials token
        auth_url = "https://accounts.spotify.com/api/token"
        auth_headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }

        auth_data = {
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret
        }
    
        try:
            response = requests.post(auth_url, headers=auth_headers, data=auth_data)
            if response.status_code == 200:
                print("✅ Spotify credentials are valid")
                return True
            else:
                print(f"❌ Spotify credentials invalid. Status: {response.status_code}")
                print(f"Response: {response.json()}")
                return False
        except Exception as e:
            print(f"❌ Error checking Spotify credentials: {e}")
            return False


def check_groq_credentials():
    """
    Check if Groq API key is valid by making a test request.
    Returns True if valid, False otherwise.
    """
    groq_api_key = os.getenv("GROQ_API_KEY")

    # Check if API key exists
    if not groq_api_key:
        print("❌ Missing Groq API key in .env file")
        return False

    # Test Groq API key with a simple chat completion request
    test_url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {groq_api_key}",
        "Content-Type": "application/json"
    }
    test_data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [{"role": "user", "content": "Hi"}],
        "max_tokens": 5
    }

    try:
        response = requests.post(test_url, headers=headers, json=test_data)
        if response.status_code == 200:
            print("✅ Groq API key is valid")
            return True
        else:
            print(f"❌ Groq API key invalid. Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error checking Groq API key: {e}")
        return False


def main():
        print("Checking API credentials...\n")
       
        spotify_valid = check_spotify_credentials()
        groq_valid = check_groq_credentials()
       
        print(f"\nCredentials Summary:")
        print(f"Spotify: {'✅ Valid' if spotify_valid else '❌ Invalid'}")
        print(f"Groq: {'✅ Valid' if groq_valid else '❌ Invalid'}")
    
        if spotify_valid and groq_valid:
            print("\n🎉 All credentials are working!")
        else:
            print("\n⚠️  Please fix invalid credentials before proceeding.")


if __name__ == "__main__":
    main()