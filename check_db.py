import sqlite3
import pandas as pd

conn = sqlite3.connect("data/bse_pharma_announcements.db")

# show tables
tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table';", conn)
print("\nTables in DB:")
print(tables)

# show cleaned data
df = pd.read_sql_query("SELECT * FROM announcements_cleaned LIMIT 20", conn)

print("\nCleaned Data Preview:")
print(df)

conn.close()