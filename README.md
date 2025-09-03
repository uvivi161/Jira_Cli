# Jira CLI Tool

A simple command-line interface (CLI) for interacting with Jira. This tool allows users to fetch issues and create new ones using Jira's REST API.

---

## Features

- Authenticate with Jira using your API token
- Fetch details of existing issues
- Create new issues
- Configured via a JSON file for simplicity

---

## Prerequisites

- Python 3.10+  
- `requests` library (`pip install requests`)  

---

## Setup

1. **Create a JSON credentials file** with your Jira details. Example format:

```json
{
  "base_url": "https://yourcompany.atlassian.net",
  "email": "user@example.com",
  "api_token": "your_api_token_here"
}
