import sqlite3
import pandas as pd

DB_PATH = "data/bse_pharma_announcements.db"


# -------- LOAD DATA --------
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM announcements", conn)
    conn.close()
    print("\nSample announced_at values:")
    print(df["announced_at"].head(5))
    return df


# -------- DATE PROCESSING --------
def process_dates(df):
    # clean string first
    df["announced_at"] = df["announced_at"].astype(str).str.replace("Z", "", regex=False)

    # parse datetime safely
    df["announced_at"] = pd.to_datetime(df["announced_at"], errors="coerce")
    df = df.dropna(subset=["announced_at"])
    # DEBUG (important)
    print("\nNull dates:", df["announced_at"].isnull().sum())

    # extract components
    df["announced_date"] = df["announced_at"].dt.date
    df["year"] = df["announced_at"].dt.year
    df["month"] = df["announced_at"].dt.month

    return df


# -------- QUARTER --------
def add_quarter(df):
    df["quarter"] = df["month"].apply(lambda x: (x - 1) // 3 + 1 if pd.notnull(x) else None)
    return df


# -------- COVID PERIOD --------
def add_covid_period(df):
    def label(year):
        if pd.isnull(year):
            return None
        elif year == 2019:
            return "pre_covid"
        elif year == 2020:
            return "covid"
        else:
            return "post_covid"

    df["covid_period"] = df["year"].apply(label)
    return df


# -------- HEADLINE FEATURES --------
def add_headline_features(df):
    df["headline_word_count"] = (
        df["headline"]
        .fillna("")
        .apply(lambda x: len(str(x).split()))
    )
    return df


# -------- FULL CLEANING PIPELINE --------
def clean_data():
    df = load_data()

    df = process_dates(df)
    df = add_quarter(df)
    df = add_covid_period(df)
    df = add_headline_features(df)

    return df


# -------- OPTIONAL: SAVE CLEANED DATA --------
def save_cleaned_data(df):
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("announcements_cleaned", conn, if_exists="replace", index=False)
    conn.close()


# -------- MAIN --------
if __name__ == "__main__":
    df = clean_data()

    print("\n✅ Cleaned Data Sample:\n")
    print(df.head())

    print("\n📊 Shape:", df.shape)

    # Save cleaned version
    save_cleaned_data(df)

    print("\n💾 Cleaned data saved to 'announcements_cleaned' table")