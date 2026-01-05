# database module for budget tracker
# handles sqlite connection and crud operations

import sqlite3
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any

# paths
DB_PATH = Path(__file__).parent / 'data.db'
SCHEMA_PATH = Path(__file__).parent.parent / 'sql' / 'schema.sql'


def get_connection() -> sqlite3.Connection:
    # returns sqlite connection with row factory enabled
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    # creates tables from schema file
    if SCHEMA_PATH.exists():
        conn = get_connection()
        with open(SCHEMA_PATH, 'r') as f:
            conn.executescript(f.read())
        conn.commit()
        conn.close()
        print(f"database initialized at {DB_PATH}")
    else:
        raise FileNotFoundError(f"schema not found: {SCHEMA_PATH}")


def dict_from_row(row: sqlite3.Row) -> Dict[str, Any]:
    # converts row to dict
    return dict(zip(row.keys(), row))


# category operations

def get_all_categories() -> List[Dict]:
    # returns all active categories
    conn = get_connection()
    cursor = conn.execute("""
        SELECT id, name, type, description, icon, is_system, is_active
        FROM categories
        WHERE is_active = 1
        ORDER BY type, name
    """)
    rows = cursor.fetchall()
    conn.close()
    return [dict_from_row(row) for row in rows]


def get_categories_by_type(cat_type: str) -> List[Dict]:
    # returns categories filtered by type
    conn = get_connection()
    cursor = conn.execute("""
        SELECT id, name, type, description, icon
        FROM categories
        WHERE is_active = 1 AND type = ?
        ORDER BY name
    """, (cat_type,))
    rows = cursor.fetchall()
    conn.close()
    return [dict_from_row(row) for row in rows]


def add_category(name: str, cat_type: str, description: str = None) -> int:
    # adds new category, returns id
    conn = get_connection()
    cursor = conn.execute("""
        INSERT INTO categories (name, type, description, is_system, is_active)
        VALUES (?, ?, ?, 0, 1)
    """, (name, cat_type, description))
    conn.commit()
    category_id = cursor.lastrowid
    conn.close()
    return category_id


# transaction operations

def get_all_transactions(
    start_date: str = None,
    end_date: str = None,
    category_id: int = None,
    tx_type: str = None,
    limit: int = 1000
) -> List[Dict]:
    # returns transactions with optional filters
    conn = get_connection()
    query = """
        SELECT 
            t.id, t.transaction_date, t.amount, t.type, t.category_id,
            c.name as category_name, t.description, t.vendor_id,
            v.name as vendor_name, t.payment_method,
            t.currency, t.exchange_rate, t.amount_try,
            t.notes, t.created_at, t.updated_at
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
        LEFT JOIN vendors v ON t.vendor_id = v.id
        WHERE 1=1
    """
    params = []
    
    if start_date:
        query += " AND t.transaction_date >= ?"
        params.append(start_date)
    if end_date:
        query += " AND t.transaction_date <= ?"
        params.append(end_date)
    if category_id:
        query += " AND t.category_id = ?"
        params.append(category_id)
    if tx_type:
        query += " AND t.type = ?"
        params.append(tx_type)
    
    query += f" ORDER BY t.transaction_date DESC LIMIT {limit}"
    
    cursor = conn.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict_from_row(row) for row in rows]


def add_transaction(
    transaction_date: str,
    amount: float,
    tx_type: str,
    category_id: int,
    description: str = None,
    vendor_id: int = None,
    payment_method: str = None,
    currency: str = 'TRY',
    exchange_rate: float = 1.0,
    notes: str = None,
    user_id: int = 1
) -> int:
    # inserts new transaction
    conn = get_connection()
    cursor = conn.execute("""
        INSERT INTO transactions 
        (transaction_date, amount, type, category_id, description, 
         vendor_id, payment_method, currency, exchange_rate, notes, user_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (transaction_date, amount, tx_type, category_id, description,
          vendor_id, payment_method, currency, exchange_rate, notes, user_id))
    conn.commit()
    tx_id = cursor.lastrowid
    conn.close()
    return tx_id


def update_transaction(tx_id: int, **kwargs) -> bool:
    # updates transaction fields
    allowed_fields = ['transaction_date', 'amount', 'type', 'category_id',
                      'description', 'vendor_id', 'payment_method',
                      'currency', 'exchange_rate', 'notes']
    
    updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
    if not updates:
        return False
    
    set_clause = ', '.join([f"{k} = ?" for k in updates.keys()])
    values = list(updates.values()) + [tx_id]
    
    conn = get_connection()
    conn.execute(f"UPDATE transactions SET {set_clause} WHERE id = ?", values)
    conn.commit()
    conn.close()
    return True


def delete_transaction(tx_id: int) -> bool:
    # deletes transaction by id
    conn = get_connection()
    cursor = conn.execute("DELETE FROM transactions WHERE id = ?", (tx_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


# budget operations

def get_all_budgets(month: str = None) -> List[Dict]:
    # returns budgets, optionally filtered by month
    conn = get_connection()
    query = """
        SELECT b.id, b.category_id, c.name as category_name, b.month, b.amount, b.notes
        FROM budgets b
        JOIN categories c ON b.category_id = c.id
    """
    params = []
    
    if month:
        query += " WHERE strftime('%Y-%m', b.month) = ?"
        params.append(month)
    
    query += " ORDER BY c.name"
    
    cursor = conn.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict_from_row(row) for row in rows]


def set_budget(category_id: int, month: str, amount: float, notes: str = None) -> int:
    # creates or updates budget for category/month
    conn = get_connection()
    
    # check if exists
    cursor = conn.execute("""
        SELECT id FROM budgets 
        WHERE category_id = ? AND strftime('%Y-%m', month) = ?
    """, (category_id, month))
    existing = cursor.fetchone()
    
    if existing:
        conn.execute("""
            UPDATE budgets SET amount = ?, notes = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (amount, notes, existing['id']))
        budget_id = existing['id']
    else:
        cursor = conn.execute("""
            INSERT INTO budgets (category_id, month, amount, notes)
            VALUES (?, ?, ?, ?)
        """, (category_id, f"{month}-01", amount, notes))
        budget_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    return budget_id


def get_budget_vs_actual(month: str) -> List[Dict]:
    # compares budget to actual spending
    conn = get_connection()
    cursor = conn.execute("""
        SELECT 
            c.id as category_id,
            c.name as category_name,
            COALESCE(b.amount, 0) as budget,
            COALESCE(SUM(t.amount_try), 0) as actual,
            COALESCE(b.amount, 0) - COALESCE(SUM(t.amount_try), 0) as remaining,
            CASE 
                WHEN COALESCE(b.amount, 0) = 0 THEN 0
                ELSE ROUND(COALESCE(SUM(t.amount_try), 0) * 100.0 / b.amount, 1)
            END as pct_used
        FROM categories c
        LEFT JOIN budgets b ON b.category_id = c.id 
            AND strftime('%Y-%m', b.month) = ?
        LEFT JOIN transactions t ON t.category_id = c.id 
            AND t.type = 'expense'
            AND strftime('%Y-%m', t.transaction_date) = ?
        WHERE c.type = 'expense' AND c.is_active = 1
        GROUP BY c.id, c.name, b.amount
        ORDER BY actual DESC
    """, (month, month))
    rows = cursor.fetchall()
    conn.close()
    return [dict_from_row(row) for row in rows]


# vendor operations

def get_all_vendors() -> List[Dict]:
    # returns all active vendors
    conn = get_connection()
    cursor = conn.execute("""
        SELECT id, name, contact_name, email, phone, category_id
        FROM vendors
        WHERE is_active = 1
        ORDER BY name
    """)
    rows = cursor.fetchall()
    conn.close()
    return [dict_from_row(row) for row in rows]


def add_vendor(name: str, category_id: int = None, contact_name: str = None) -> int:
    # adds new vendor
    conn = get_connection()
    cursor = conn.execute("""
        INSERT INTO vendors (name, category_id, contact_name, is_active)
        VALUES (?, ?, ?, 1)
    """, (name, category_id, contact_name))
    conn.commit()
    vendor_id = cursor.lastrowid
    conn.close()
    return vendor_id


# utility functions

def execute_raw_query(query: str, params: tuple = ()) -> List[Dict]:
    # runs raw sql query
    conn = get_connection()
    cursor = conn.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict_from_row(row) for row in rows]


def get_table_count(table: str) -> int:
    # returns row count for table
    conn = get_connection()
    cursor = conn.execute(f"SELECT COUNT(*) as count FROM {table}")
    count = cursor.fetchone()['count']
    conn.close()
    return count


if __name__ == '__main__':
    # test connection
    print(f"db path: {DB_PATH}")
    if DB_PATH.exists():
        print("database exists")
        conn = get_connection()
        cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
        for row in cursor.fetchall():
            count = get_table_count(row['name'])
            print(f"  {row['name']}: {count} rows")
        conn.close()
    else:
        print("database not found, run seed_db.py first")
