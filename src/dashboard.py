import sqlite3
import pandas as pd
import plotly.express as px

conn = sqlite3.connect("data/warehouse.db")

query = """
SELECT client, primary_language, COUNT(*) as repo_count
FROM client_repos
GROUP BY client, primary_language
"""
df = pd.read_sql_query(query, conn)

fig = px.bar(df, x="client", y="repo_count", color="primary_language", title="Tech Stack by Client")
fig.write_html("dashboards/client_dashboard.html")

print("Dashboard saved!")