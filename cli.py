from setup import save_config, authenticate
from jira_api import get_issue, create_issue
import json


def load_credentials_from_file():
    while True:
        file_path = input("Enter path to your JSON file: ").strip()
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                creds = json.load(f)

            # ניקוי הטוקן מכל whitespace בעייתי
            api_token = creds.get("api_token", "").replace("\r", "").replace("\n", "").strip()
            base_url = creds.get("base_url", "").strip()
            email = creds.get("email", "").strip()

            if not base_url or not email or not api_token:
                print("All fields (base_url, email, api_token) are required. Try again.")
                continue

            return base_url, email, api_token

        except FileNotFoundError:
            print("File not found. Try again.")
        except json.JSONDecodeError:
            print("Invalid JSON. Please make sure your file is a valid JSON.")


def menu():
    while True:
        print("\n--- Jira CLI ---")
        print("1. Setup Jira connection")
        print("2. Get an Issue")
        print("3. Create an Issue")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            base_url, email, api_token = load_credentials_from_file()
            # print(f"bURL: {base_url}, email: {email}, api_token length: {len(api_token)}")
            success = authenticate(base_url, email, api_token)
            if not success:
                print("Failed to authenticate. Check your credentials.")
                continue  # או בקשה להכניס שוב
        elif choice == "2":
            issue_key = input("Enter issue key: ")
            get_issue(issue_key)
        elif choice == "3":
            project_key = input("Project key: ")
            summary = input("Summary: ")
            description = input("Description: ")
            create_issue(project_key, summary, description)
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid option, try again.")