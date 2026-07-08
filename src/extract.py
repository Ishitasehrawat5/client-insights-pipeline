import requests

CLIENTS = ["spotify", "netflix", "airbnb", "stripe", "duckdb"]

def fetch_repos(org):
    url = f"https://api.github.com/orgs/{org}/repos"
    params = {"per_page": 10}
    response = requests.get(url, params=params)
    data = response.json()
    return data

all_rows = []

for client in CLIENTS:
    repos = fetch_repos(client)
    for repo in repos:
        row = {
            "client": client,
            "repo_name": repo["name"],
            "primary_language": repo["language"],
            "stars": repo["stargazers_count"],
            "open_issues": repo["open_issues_count"],
            "forks": repo["forks_count"],
            "last_updated": repo["updated_at"],
        }
        all_rows.append(row)

print(len(all_rows))
print(all_rows[0])

import pandas as pd

df = pd.DataFrame(all_rows)
df.to_csv("data/raw_repos.csv", index=False)
print("Saved!")