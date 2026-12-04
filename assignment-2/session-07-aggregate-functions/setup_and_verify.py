"""
Session 7: Aggregate Functions (tiffin_orders)
Execution & Verification Script

Demonstrates and verifies:
- Setup: Create 'tiffin_orders' table and populate 12 sample tiffin orders
- Pre-Update Check & Safe Update: Run SELECT with WHERE delivery_minutes > 60 before UPDATE
- Query 1: COUNT(*) as total_orders and COUNT(rating) as rated_orders
- Query 2: KPI summary (revenue_inr, avg_price_inr, fastest_min, slowest_min)
- Query 3: NULL handling comparison (avg_rating vs avg_rating_null_as_zero vs unrated_orders)
- Query 4: Business report for Jain meals ordered in February 2026 (WHERE + BETWEEN, no GROUP BY)
- Top-to-bottom execution check of tiffin_aggregates.sql
"""

import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "tiffin_orders.db")
AGGREGATES_SQL = os.path.join(BASE_DIR, "tiffin_aggregates.sql")


def main():
    print("=" * 75)
    print("SESSION 7: AGGREGATE FUNCTIONS - Automated Verification")
    print("=" * 75)

    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # ---------------------------------------------------------
    # 1. Create and Seed tiffin_orders
    # ---------------------------------------------------------
    print("\n[SETUP] Creating 'tiffin_orders' table and inserting 12 sample orders...")
    cursor.execute("""
        CREATE TABLE tiffin_orders (
            order_id INTEGER PRIMARY KEY,
            customer_name VARCHAR(100) NOT NULL,
            meal_type VARCHAR(50) NOT NULL,
            quantity INTEGER NOT NULL,
            price_inr REAL NOT NULL,
            delivery_minutes INTEGER NOT NULL,
            rating REAL,
            order_date DATE NOT NULL
        );
    """)

    orders_data = [
        (1,  "Aarav Mehta",   "Jain",          2, 180.00, 32, 4.8, "2026-02-03"),
        (2,  "Priya Shah",    "Regular Veg",   1, 150.00, 45, 4.2, "2026-02-05"),
        (3,  "Rohan Desai",   "Jain",          1, 180.00, 68, 4.0, "2026-02-08"),  # > 60 min -> NULL
        (4,  "Sneha Patel",   "Special Thali", 3, 240.00, 28, 4.9, "2026-02-10"),
        (5,  "Karan Joshi",   "Mini Thali",    2, 120.00, 72, 3.8, "2026-02-12"),  # > 60 min -> NULL
        (6,  "Diya Jain",     "Jain",          2, 190.00, 38, 4.6, "2026-02-14"),
        (7,  "Vikram Rao",    "Regular Veg",   1, 150.00, 25, 4.5, "2026-02-18"),
        (8,  "Neha Kapoor",   "Jain",          3, 180.00, 41, 4.7, "2026-02-24"),
        (9,  "Ananya Iyer",   "Special Thali", 1, 250.00, 65, 3.5, "2026-02-26"),  # > 60 min -> NULL
        (10, "Siddharth Nair","Mini Thali",    2, 120.00, 30, 4.3, "2026-01-27"),  # Jan 2026
        (11, "Meera Parekh",  "Jain",          1, 185.00, 35, 4.4, "2026-01-29"),  # Jan 2026 Jain
        (12, "Arjun Verma",   "Regular Veg",   2, 160.00, 52, 4.1, "2026-03-03"),  # Mar 2026
    ]
    cursor.executemany(
        "INSERT INTO tiffin_orders VALUES (?, ?, ?, ?, ?, ?, ?, ?);",
        orders_data,
    )
    conn.commit()
    print("[OK] Seeded 12 rows into tiffin_orders.")

    # ---------------------------------------------------------
    # 2. Task 3 (Part A): Pre-UPDATE SELECT + UPDATE with WHERE
    # ---------------------------------------------------------
    print("\n[STEP 1] Pre-UPDATE check (SELECT with WHERE delivery_minutes > 60):")
    df_pre = pd.read_sql_query(
        """
        SELECT order_id, customer_name, meal_type, delivery_minutes, rating
        FROM tiffin_orders
        WHERE delivery_minutes > 60;
        """,
        conn,
    )
    print(df_pre.to_string(index=False))

    cursor.execute("""
        UPDATE tiffin_orders
        SET rating = NULL
        WHERE delivery_minutes > 60;
    """)
    conn.commit()
    print(f"[OK] Updated {cursor.rowcount} late orders (delivery_minutes > 60) -> rating = NULL.")

    print("\n--- Current tiffin_orders Table ---")
    df_all = pd.read_sql_query("SELECT * FROM tiffin_orders;", conn)
    print(df_all.to_string(index=False))

    # ---------------------------------------------------------
    # 3. Execute tiffin_aggregates.sql top-to-bottom
    # ---------------------------------------------------------
    print("\n[STEP 2-5] Executing tiffin_aggregates.sql top-to-bottom...")
    with open(AGGREGATES_SQL, "r", encoding="utf-8") as f:
        sql_lines = [line for line in f if not line.lstrip().startswith("--")]

    statements = [s.strip() for s in "".join(sql_lines).split(";") if s.strip()]
    results = []
    for stmt in statements:
        df_res = pd.read_sql_query(stmt, conn)
        results.append(df_res)
        print(f"\n--- Query {len(results)} Result ---")
        print(df_res.to_string(index=False))

    # Assertions to verify exact task requirements
    assert len(results) == 4, f"Expected 4 queries in tiffin_aggregates.sql, got {len(results)}"
    q1, q2, q3, q4 = results

    total_orders = int(q1.loc[0, "total_orders"])
    rated_orders = int(q1.loc[0, "rated_orders"])
    unrated_orders = int(q3.loc[0, "unrated_orders"])
    assert total_orders - rated_orders == unrated_orders, (
        f"Mismatch: {total_orders} - {rated_orders} != {unrated_orders}"
    )
    print(
        f"\n[CHECK] Confirmed: unrated_orders ({unrated_orders}) == "
        f"total_orders ({total_orders}) - rated_orders ({rated_orders})"
    )

    conn.close()
    print("\n[OK] All Session 7 tasks verified successfully!")


if __name__ == "__main__":
    main()
