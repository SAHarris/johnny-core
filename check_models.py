import urllib.request
import json
import os

# 1. Get Key from Config
config_path = "config/johnny.conf"
api_key = None
try:
    with open(config_path, "r") as f:
        for line in f:
            if line.startswith("GEMINI_API_KEY="):
                api_key = line.strip().split("=", 1)[1]
                break
except FileNotFoundError:
    print("Error: Could not find config/johnny.conf")
    exit(1)

if not api_key:
    print("Error: No API Key found.")
    exit(1)

# 2. Hit the Models Endpoint
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"

try:
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())
        print(f"\n{'MODEL NAME':<40} {'DISPLAY NAME'}")
        print("-" * 60)
        for model in data.get('models', []):
            name = model['name'].replace('models/', '')
            display = model.get('displayName', 'Unknown')
            # Filter for Gemini models only
            if 'gemini' in name:
                print(f"{name:<40} {display}")
                
except Exception as e:
    print(f"Error fetching models: {e}")