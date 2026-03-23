import sqlite3
import pandas as pd

DB_PATH = "data/bse_pharma_announcements.db"


# -------- LOAD CLEANED DATA --------
def load_cleaned_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM announcements_cleaned", conn)
    conn.close()
    return df


# -------- 1. VOLUME COMPARISON --------
def volume_comparison(df):
    result = (
        df.groupby(["company_name", "covid_period"])
        .size()
        .reset_index(name="count")
        .sort_values(["company_name", "covid_period"])
    )
    return result


# -------- 2. CATEGORY DISTRIBUTION --------
def category_distribution(df):
    result = (
        df.groupby(["company_name", "category"])
        .size()
        .reset_index(name="count")
        .sort_values(["company_name", "count"], ascending=[True, False])
    )
    return result


# -------- 3. QUARTERLY TRENDS --------
def quarterly_trends(df):
    result = (
        df.groupby(["company_name", "year", "quarter"])
        .size()
        .reset_index(name="count")
        .sort_values(["company_name", "year", "quarter"])
    )
    return result


# -------- MAIN AGGREGATION --------
def run_aggregation():
    df = load_cleaned_data()

    vol = volume_comparison(df)
    cat = category_distribution(df)
    qtr = quarterly_trends(df)

    return vol, cat, qtr


# -------- MAIN --------
if __name__ == "__main__":
    vol, cat, qtr = run_aggregation()

    print("\n📊 Volume Comparison:\n")
    print(vol.head(10))

    print("\n📊 Category Distribution:\n")
    print(cat.head(10))

    print("\n📊 Quarterly Trends:\n")
    print(qtr.head(10))