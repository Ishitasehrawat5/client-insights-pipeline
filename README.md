# Client Tech Stack & Delivery Risk Pipeline

A data pipeline that extracts, cleans, loads, analyzes, and visualizes technology and risk data - built as a portfolio project simulating a real client analytics engagement.

## What this project does

1. **Extract** - pulls live repo and language data from the GitHub API for 5 organizations
2. **Clean** - validates the data: checks for missing values, duplicates, and bad dates, and fixes them with documented reasoning
3. **Load** - loads the cleaned data into a SQL database (SQLite, used here as a lightweight stand-in for Snowflake)
4. **Analyze** - runs SQL queries to answer real business questions (tech stack breakdown, delivery risk flagging)
5. **Visualize** - builds an interactive dashboard from the SQL results

## Tools used

Python · pandas · SQL (SQLite) · Plotly · GitHub REST API