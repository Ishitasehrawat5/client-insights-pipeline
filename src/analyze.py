import sqlite3
import pandas as pd

conn = sqlite3.connect("data/warehouse.db")

query = """
SELECT client, repo_name, open_issues, stars,
    CASE
        WHEN open_issues > 100 THEN 'HIGH RISK'
        WHEN open_issues > 30 THEN 'WATCH'
        ELSE 'OK'
    END as risk_flag
FROM client_repos
ORDER BY open_issues DESC
"""
result = pd.read_sql_query(query, conn)
print(result.to_string())