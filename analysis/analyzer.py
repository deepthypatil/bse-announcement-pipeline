import json
from groq import Groq
from analysis.aggregator import run_aggregation
import os

from dotenv import load_dotenv

load_dotenv()


# -------- CONFIG --------
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# -------- CLEAN OUTPUT --------
def clean_json_output(text):
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)


# -------- MAIN --------
def run_analysis():
    vol, cat, qtr = run_aggregation()

    # ✅ 1. FULL CONTROL IN PYTHON (NO LLM CALCULATIONS)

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

    # ✅ 2. STRICT PROMPT (LLM = INTERPRETER ONLY)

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

    # ✅ 3. CALL GROQ
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    insights = clean_json_output(response.choices[0].message.content)

    # ✅ 4. FINAL OUTPUT (CONTROLLED STRUCTURE)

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