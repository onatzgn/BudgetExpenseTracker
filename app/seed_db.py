#!/usr/bin/env python3
# database seeding script
# initializes db and loads sample data from csv files

import sqlite3
import csv
from pathlib import Path
from datetime import datetime

# paths
APP_DIR = Path(__file__).parent
PROJECT_DIR = APP_DIR.parent
DB_PATH = APP_DIR / 'data.db'
SCHEMA_PATH = PROJECT_DIR / 'sql' / 'schema.sql'
DATA_DIR = PROJECT_DIR / 'data'


def init_database():
    # creates fresh database with schema
    print(f"initializing database at {DB_PATH}...")
    
    if DB_PATH.exists():
        DB_PATH.unlink()
        print("  removed existing db")
    
    if not SCHEMA_PATH.exists():
        raise FileNotFoundError(f"schema not found: {SCHEMA_PATH}")
    
    conn = sqlite3.connect(str(DB_PATH))
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    print("  schema created")


def load_categories():
    # loads categories from csv
    csv_path = DATA_DIR / 'sample_categories.csv'
    if not csv_path.exists():
        print(f"  warning: {csv_path} not found")
        return 0
    
    conn = sqlite3.connect(str(DB_PATH))
    count = 0
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                conn.execute("""
                    INSERT OR REPLACE INTO categories 
                    (id, name, type, description, icon, is_system, is_active)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    int(row['id']),
                    row['name'],
                    row['type'],
                    row.get('description', ''),
                    row.get('icon', ''),
                    int(row.get('is_system', 1)),
                    int(row.get('is_active', 1))
                ))
                count += 1
            except Exception as e:
                print(f"  error: {e}")
    
    conn.commit()
    conn.close()
    return count


def load_budgets():
    # loads budgets from csv
    csv_path = DATA_DIR / 'sample_budgets.csv'
    if not csv_path.exists():
        print(f"  warning: {csv_path} not found")
        return 0
    
    conn = sqlite3.connect(str(DB_PATH))
    count = 0
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                conn.execute("""
                    INSERT OR REPLACE INTO budgets 
                    (id, category_id, month, amount, notes)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    int(row['id']),
                    int(row['category_id']),
                    row['month'],
                    float(row['amount']),
                    row.get('notes', '')
                ))
                count += 1
            except Exception as e:
                print(f"  error: {e}")
    
    conn.commit()
    conn.close()
    return count


def load_transactions():
    # loads transactions from csv
    csv_path = DATA_DIR / 'sample_transactions.csv'
    if not csv_path.exists():
        print(f"  warning: {csv_path} not found")
        return 0
    
    conn = sqlite3.connect(str(DB_PATH))
    count = 0
    vendor_cache = {}
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                # handle vendor
                vendor_name = row.get('vendor_name', '').strip()
                vendor_id = None
                
                if vendor_name:
                    if vendor_name in vendor_cache:
                        vendor_id = vendor_cache[vendor_name]
                    else:
                        cursor = conn.execute(
                            "SELECT id FROM vendors WHERE name = ?", 
                            (vendor_name,)
                        )
                        existing = cursor.fetchone()
                        if existing:
                            vendor_id = existing[0]
                        else:
                            cursor = conn.execute(
                                "INSERT INTO vendors (name, is_active) VALUES (?, 1)",
                                (vendor_name,)
                            )
                            vendor_id = cursor.lastrowid
                        vendor_cache[vendor_name] = vendor_id
                
                # insert transaction
                conn.execute("""
                    INSERT INTO transactions 
                    (id, transaction_date, amount, type, category_id, description,
                     vendor_id, payment_method, currency, exchange_rate, user_id)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
                """, (
                    int(row['id']),
                    row['transaction_date'],
                    float(row['amount']),
                    row['type'],
                    int(row['category_id']),
                    row.get('description', ''),
                    vendor_id,
                    row.get('payment_method', ''),
                    row.get('currency', 'TRY'),
                    float(row.get('exchange_rate', 1.0))
                ))
                count += 1
            except Exception as e:
                print(f"  error row {row.get('id', '?')}: {e}")
    
    conn.commit()
    conn.close()
    return count


def verify_data():
    # prints data summary
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    
    tables = ['users', 'categories', 'vendors', 'transactions', 'budgets']
    
    print("\ndata verification:")
    for table in tables:
        cursor = conn.execute(f"SELECT COUNT(*) as count FROM {table}")
        count = cursor.fetchone()['count']
        print(f"  {table}: {count} rows")
    
    # monthly totals
    cursor = conn.execute("""
        SELECT 
            strftime('%Y-%m', transaction_date) as month,
            SUM(CASE WHEN type = 'income' THEN amount_try ELSE 0 END) as income,
            SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) as expense
        FROM transactions
        GROUP BY strftime('%Y-%m', transaction_date)
        ORDER BY month
    """)
    
    print("\nmonthly summary:")
    for row in cursor.fetchall():
        income = row['income'] or 0
        expense = row['expense'] or 0
        print(f"  {row['month']}: income {income:,.0f} / expense {expense:,.0f}")
    
    conn.close()


def main():
    print("=" * 50)
    print("budget tracker - database seeder")
    print("=" * 50)
    
    try:
        init_database()
        
        print("\nloading sample data...")
        cat_count = load_categories()
        print(f"  {cat_count} categories")
        
        budget_count = load_budgets()
        print(f"  {budget_count} budgets")
        
        tx_count = load_transactions()
        print(f"  {tx_count} transactions")
        
        verify_data()
        
        print("\n" + "=" * 50)
        print("done!")
        print(f"database: {DB_PATH}")
        print("=" * 50)
        
    except Exception as e:
        print(f"\nerror: {e}")
        raise


if __name__ == '__main__':
    main()
