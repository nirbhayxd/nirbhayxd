import os
import requests
import re

# Setup
token = os.environ.get("GITHUB_TOKEN")
username = "nirbhayxd"

# Fetch recent repos
headers = {"Authorization": f"token {token}"} if token else {}
url = f"https://api.github.com/users/{username}/repos?sort=pushed&per_page=5"
response = requests.get(url, headers=headers)
repos = response.json()

# Build the markdown list
recent_md = "### 🚀 Recently Pushed\n\n"
for repo in repos:
    if not repo.get("fork"):
        name = repo['name']
        link = repo['html_url']
        desc = repo.get('description') or "No description provided."
        recent_md += f"- **[{name}]({link})** — {desc}\n"

# Read README
with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

# Replace content between markers
start_marker = "<!-- RECENTLY_PUSHED_START -->"
end_marker = "<!-- RECENTLY_PUSHED_END -->"

pattern = re.compile(f"{start_marker}.*?{end_marker}", re.DOTALL)
new_content = pattern.sub(f"{start_marker}\n{recent_md}\n{end_marker}", content)

# Write back
with open("README.md", "w", encoding="utf-8") as f:
    f.write(new_content)
