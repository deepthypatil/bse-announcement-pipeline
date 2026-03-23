import sqlite3

DB_PATH = "data/bse_pharma_announcements.db"

def create_table():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS announcements (
        announcement_id TEXT PRIMARY KEY,
        company_name TEXT,
        scrip_code TEXT,
        announced_at TEXT,
        category TEXT,
        subcategory TEXT,
        headline TEXT,
        has_attachment INTEGER,
        scraped_at TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_records(records):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.executemany("""
    INSERT OR IGNORE INTO announcements (
        announcement_id,
        company_name,
        scrip_code,
        announced_at,
        category,
        subcategory,
        headline,
        has_attachment,
        scraped_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, [
        (
            r["announcement_id"],
            r["company_name"],
            r["scrip_code"],
            r["announced_at"],
            r["category"],
            r["subcategory"],
            r["headline"],
            r["has_attachment"],
            r["scraped_at"]
        )
        for r in records
    ])

    conn.commit()
    conn.close()