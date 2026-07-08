import pandas as pd

df = pd.read_csv("data/raw_repos.csv")
print(df.shape)
print(df.head())

print(df.isna().sum())

df["primary_language"] = df["primary_language"].fillna("unspecified")

print(df["primary_language"].isna().sum())

print(df.duplicated().sum())

df["last_updated"] = pd.to_datetime(df["last_updated"], errors="coerce")
print(df["last_updated"].isna().sum())

df.to_csv("data/clean_repos.csv", index=False)
print("Clean data saved!")
