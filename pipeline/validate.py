import sqlite3
import pandas as pd

DB_PATH = "data/bse_pharma_announcements.db"


# -------- LOAD DATA --------
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM announcements_cleaned", conn)
    conn.close()
    return df


# -------- VALIDATION CHECKS --------
def validate_data(df):
    print("\n🔍 VALIDATION REPORT\n")

    # 1. Total rows
    print(f"Total rows: {len(df)}")

    # 2. Duplicate check
    duplicates = df["announcement_id"].duplicated().sum()
    print(f"Duplicate announcement_id: {duplicates}")

    # 3. Null checks
    null_announced = df["announced_at"].isnull().sum()
    null_headline = df["headline"].isnull().sum()

    print(f"Null announced_at: {null_announced}")
    print(f"Null headline: {null_headline}")
    if df["announced_at"].isnull().sum() > 0:
        print("\n⚠️ Sample problematic rows:")
        print(df[df["announced_at"].isnull()][["announcement_id", "announced_at"]].head())
        
    df["announced_at"] = pd.to_datetime(df["announced_at"], errors="coerce")
    # 4. Date range check
    print("\nDate Range:")
    print(f"Min date: {df['announced_at'].min()}")
    print(f"Max date: {df['announced_at'].max()}")

    # 5. Unique companies
    print("\nUnique companies:", df["company_name"].nunique())

    # 6. Covid period distribution
    print("\nCovid period distribution:")
    print(df["covid_period"].value_counts())

    # 7. Category distribution (top 5)
    print("\nTop categories:")
    print(df["category"].value_counts().head())

    print("\n✅ Validation complete\n")


# -------- MAIN --------
if __name__ == "__main__":
    df = load_data()
    validate_data(df)