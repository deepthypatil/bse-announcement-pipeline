import json
import os
import sqlite3
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# -------- CONFIG --------
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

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


# -------- CLEAN OUTPUT --------
def clean_json_output(text):
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)


# -------- MAIN ANALYSIS --------
def run_analysis():
    vol, cat, qtr = run_aggregation()

    # ✅ Python-controlled summaries (NO LLM computation)
    vol_summary = vol.groupby("covid_period")["count"].sum().to_dict()

    top_categories = (
        cat.groupby("category")["count"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .to_dict()
    )

    qtr_summary = (
        qtr.groupby(["year", "quarter"])["count"]
        .sum()
        .reset_index()
        .to_dict(orient="records")
    )

    # ✅ STRICT PROMPT
    prompt = f"""
You are a senior data analyst.

IMPORTANT RULES:
- DO NOT calculate anything
- DO NOT modify numbers
- ONLY interpret given data
- DO NOT repeat raw numbers unnecessarily
- Return ONLY valid JSON (no markdown, no explanation)

DATA:

TOTAL VOLUME:
{vol_summary}

TOP CATEGORIES:
{top_categories}

QUARTERLY TRENDS:
{qtr_summary}

TASK:
Generate insights ONLY.

OUTPUT FORMAT:
{{
  "covid_impact": "...",
  "key_findings": [
    "...",
    "...",
    "..."
  ]
}}
"""

    # ✅ CALL GROQ
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    insights = clean_json_output(response.choices[0].message.content)

    # ✅ FINAL STRUCTURED OUTPUT
    final_output = {
        "volume_comparison": vol_summary,
        "top_categories": top_categories,
        "quarterly_trends": qtr_summary,
        "covid_impact": insights["covid_impact"],
        "key_findings": insights["key_findings"]
    }

    return final_output


# -------- EXECUTION --------
if __name__ == "__main__":
    result = run_analysis()

    print("\n📊 FINAL OUTPUT:\n")
    print(json.dumps(result, indent=4))