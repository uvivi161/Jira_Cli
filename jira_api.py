import requests
from setup import load_config


def get_issue(issue_key):
    creds = load_config()
    if not creds:
        print("Config file not found or invalid.")
        return

    base_url = creds.get("base_url", "").strip()
    email = creds.get("email", "").strip()
    api_token = creds.get("api_token", "").replace("\r", "").replace("\n", "").strip()

    url = f"{base_url}/rest/api/2/issue/{issue_key}"

    try:
        response = requests.get(url, auth=(email, api_token))

        if response.status_code == 404:
            print(f"Issue '{issue_key}' not found.")
            return
        elif response.status_code == 401:
            print("Authentication failed. Check your credentials.")
            return
        elif response.status_code != 200:
            print(f"Failed to fetch issue: {response.status_code}")
            return

        try:
            data = response.json()
            fields = data.get("fields", {})

            print("\n=== Issue Details ===")
            print(f"Key: {data.get('key')}")
            print(f"Summary: {fields.get('summary')}")
            print(f"Status: {fields.get('status', {}).get('name')}")
            print(f"Priority: {fields.get('priority', {}).get('name')}")
            print(f"Reporter: {fields.get('reporter', {}).get('displayName')}")
            assignee = fields.get('assignee')
            print(f"Assignee: {assignee.get('displayName') if assignee else 'Unassigned'}")
            print(f"Created: {fields.get('created')}")
            print(f"Updated: {fields.get('updated')}")
            print(f"Description: {fields.get('description')}")
            print("====================\n")

        except ValueError:
            print("Received response is not valid JSON.")
            print(response.text)

    except requests.RequestException as e:
        print(f"Error connecting to Jira: {e}")


def create_issue(project_key, summary, description):
    config = load_config()
    if not config:
        print("Please run setup first.")
        return

    url = f"{config['base_url']}/rest/api/2/issue"
    payload = {
        "fields": {
            "project": {"key": project_key},
            "summary": summary,
            "description": description,
            "issuetype": {"name": "Task"}
        }
    }

    response = requests.post(url, json=payload, auth=(config['email'], config['api_token']))
    if response.status_code == 201:
        print(f"Issue created successfully: {response.json()['key']}")
    else:
        print(f"Error creating issue: {response.status_code} - {response.text}")