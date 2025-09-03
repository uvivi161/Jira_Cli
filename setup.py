import json
import requests
CONFIG_FILE = "config.json"


def save_config(base_url, email, api_token):
    print(f"bURL {base_url}, email {email}, api {api_token} ")
    config = {
        "base_url": base_url,
        "email": email,
        "api_token": api_token
    }
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f)
    #print("Configuration saved successfully.")


def load_config():
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

#
# def authenticate(base_url, email, api_token):
#     # כאן את שולחת בקשה ל-Jira כדי לבדוק אם ההתחברות חוקית
#     # לדוגמה באמצעות requests:
#     print("authenticate")
#     import requests
#     try:
#         response = requests.get(
#             f"{base_url}/rest/api/2/myself",
#             auth=(email, api_token)
#         )
#         return response.status_code == 200
#     except:
#         return False


def authenticate(base_url, email, api_token):
    try:
        response = requests.get(
            f"{base_url}/rest/api/2/myself",
            auth=(email, api_token)
        )
        if response.status_code == 200:
            print("Authentication successful")
            return True
        else:
            return False
    except requests.RequestException as e:
        print(f"Error connecting to Jira: {e}")
        return False
