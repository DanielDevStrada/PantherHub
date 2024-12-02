import requests

# Azure DevOps API URL for creating pull requests
url = "https://dev.azure.com/UWM-Capstone/PantherHub/_apis/git/repositories/PantherHub/pullrequests?api-version=6.0"

# Request headers (replace with your Azure DevOps PAT)
headers = {
    "Content-Type": "application/json",
    "Authorization": "Python Pull Request ***REMOVED***",  # Use your Personal Access Token (PAT) for authentication
}

# Request payload (replace with your pull request details)
data = {
    "sourceRefName": "refs/heads/feature-branch",
    "targetRefName": "refs/heads/main",
    "title": "My Pull Request",
    "description": "Detailed description of changes",
}

# Send POST request to create pull request
response = requests.post(url, headers=headers, json=data)

# Print response status and content
print(f"Status Code: {response.status_code}")
print(f"Response: {response.json()}")
