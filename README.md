# 🚀 AI-Powered BSE Announcement Analysis Pipeline

## 📌 Overview

This project builds a **production-style end-to-end data pipeline** that extracts, processes, and analyzes corporate announcements from the Bombay Stock Exchange (BSE).

It demonstrates:

* API reverse engineering
* Scalable data scraping
* Data engineering & feature creation
* Aggregation-based analytics
* LLM-powered insight generation (Groq)

---

## ⚙️ Tech Stack

* **Python** — core pipeline
* **Requests** — API calls
* **Pandas** — data processing
* **SQLite** — storage
* **Groq (LLaMA 3.1)** — LLM insights

---

## 🔄 Pipeline Architecture

```
BSE API (Reverse Engineered)
        ↓
Python Scraper (requests)
        ↓
SQLite Database
        ↓
Data Cleaning (pandas)
        ↓
Feature Engineering
        ↓
Aggregation Layer
        ↓
LLM Analysis (Groq)
        ↓
Structured JSON Insights
```

---

## 🔍 Key Features

### ✅ 1. API Reverse Engineering

* Identified hidden BSE API using Chrome DevTools (XHR)
* Replaced HTML scraping with structured API calls
* The reason why i had to use chrome devtools to find the API and didnt use beautifulsoup is that, such websites dont store their data in html files. they are extracted then and there using API and stored in js files. hence we have to reverse engineeer the api.

---

### ✅ 2. Robust Scraping

* Multi-company, multi-year data collection (2019–2021)
* Monthly batching to avoid API limits 
* Retry logic + rate limiting

---

### ✅ 3. Data Engineering

* Date parsing and normalization
* Derived features:

  * year, month, quarter
  * covid_period segmentation
  * headline_word_count

---

### ✅ 4. Aggregation Layer

* Company vs COVID period analysis
* Category distribution
* Quarterly trends

---

### ✅ 5. LLM Integration (Correctly Designed)

* Numerical computations handled in Python
* LLM used only for **interpretation**
* Prevents hallucination

---

## 📊 Sample Output

```json
{
  "volume_comparison": {
    "pre_covid": 1085,
    "covid": 1021,
    "post_covid": 1100
  },
  "covid_impact": "Announcement activity dipped during COVID and recovered post-pandemic",
  "top_categories": {
    "Company Update": 2486,
    "Others": 381
  },
  "key_findings": [
    "Company Update dominates corporate disclosures",
    "COVID period shows a slight dip in activity",
    "Quarterly spikes align with reporting cycles"
  ]
}
```

---

## 🚀 How to Run

```bash
# Step 1: Scrape data
python -m scraper.scraper

# Step 2: Clean data
python -m pipeline.cleaner

IMPORTANT: before the next step, note that it will create a database in your data folder. i used SQLite. you can use any

# Step 3: Aggregate
python -m analysis.aggregator

IMPORTANT: before the below step, make sure to have an api key. i used groq api in my implementation. you can use any

# Step 4: Analyze (LLM)
python -m analysis.analyzer
```

---

## 🧠 Key Learnings

* Reverse engineering APIs is more reliable than HTML scraping
* Data pipelines require validation at every stage
* LLMs should not be used for numerical computation
* Structured input → better AI output

---

## 📈 Future Improvements

* Async scraping for scalability
* PostgreSQL for large-scale storage
* Streamlit dashboard for visualization
* Real-time data ingestion

---

## 🎯 Why This Project Stands Out

* End-to-end pipeline (not just scraping)
* Real-world debugging and data issues handled
* Correct use of LLMs (no hallucination)
* Industry-relevant architecture

---

## 👤 Author

Built by Deepthy Patil.

---
