import requests
import time
import random
from datetime import datetime, timedelta
from scraper.config import BASE_URL, HEADERS, COMPANIES
from pipeline.db import create_table, insert_records
from datetime import timezone
create_table()
# -------- Generate Monthly Date Ranges --------
def generate_month_ranges(start_year=2019, end_year=2021):
    ranges = []

    for year in range(start_year, end_year + 1):
        for month in range(1, 13):
            start = datetime(year, month, 1)

            if month == 12:
                end = datetime(year, month, 31)
            else:
                end = datetime(year, month + 1, 1) - timedelta(days=1)

            ranges.append((
                start.strftime("%Y%m%d"),
                end.strftime("%Y%m%d")
            ))

    return ranges


# -------- API CALL WITH RETRY --------
def fetch_data(params, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = requests.get(BASE_URL, params=params, headers=HEADERS, timeout=10)

            if response.status_code != 200:
                print(f"⚠️ Status {response.status_code}")
                continue

            try:
                data = response.json()
            except:
                print("⚠️ JSON decode error")
                print(response.text[:200])
                continue

            return data

        except requests.exceptions.RequestException as e:
            print(f"⚠️ Request failed: {e}")

        # exponential backoff
        sleep_time = 2 ** attempt
        print(f"Retrying in {sleep_time}s...")
        time.sleep(sleep_time)

    print("❌ Failed after retries")
    return None


# -------- SCRAPE SINGLE COMPANY --------
def scrape_company(company_name, scrip_code):
    print(f"\n🔹 Scraping {company_name} ({scrip_code})\n")

    all_records = []
    date_ranges = generate_month_ranges()

    for start_date, end_date in date_ranges:
        batch = []
        params = {
            "pageno": 1,
            "strCat": "-1",
            "strPrevDate": start_date,
            "strScrip": scrip_code,
            "strSearch": "P",
            "strToDate": end_date,
            "strType": "C",
            "subcategory": "-1"
        }

        data = fetch_data(params)

        if not data:
            continue

        announcements = data.get("Table", [])

        print(f"{start_date} → {len(announcements)} records")

        for item in announcements:
            

            record = {
            "announcement_id": item.get("NEWSID"),
            "company_name": company_name,
            "scrip_code": scrip_code,
            "announced_at": item.get("NEWS_DT"),   # FIXED
            "category": item.get("CATEGORYNAME"),
            "subcategory": item.get("NEWSSUB"), # FIXED
            "headline": item.get("HEADLINE"),
            "has_attachment": 1 if item.get("ATTACHMENTNAME") else 0,
            "scraped_at": datetime.now(timezone.utc).isoformat()  # FIXED
            }

            batch.append(record)
        insert_records(batch)
        all_records.extend(batch)
        # -------- RATE LIMITING --------
        time.sleep(random.uniform(2, 4))
    return all_records


# -------- SCRAPE ALL COMPANIES --------
def scrape_all():
    all_data = []

    for company_name, scrip_code in COMPANIES.items():
        company_data = scrape_company(company_name, scrip_code)
        all_data.extend(company_data)

    print(f"\n✅ Total records scraped: {len(all_data)}")
    return all_data


# -------- MAIN --------
if __name__ == "__main__":
    data = scrape_all()

    # TEMP: just print sample
    print("\nSample records:\n")
    for row in data[:5]:
        print(row)