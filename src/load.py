import sqlite3
import pandas as pd

df = pd.read_csv("data/clean_repos.csv")

conn = sqlite3.connect("data/warehouse.db")
df.to_sql("client_repos", conn, if_exists="replace", index=False)
conn.close()

print("Loaded into warehouse.db")