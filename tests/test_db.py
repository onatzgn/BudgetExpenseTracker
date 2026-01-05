# tests for db module

import pytest
import sqlite3
from pathlib import Path
import sys
import os

# add app to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app import db


class TestDatabase:
    
    def test_connection(self):
        # test db connection works
        conn = db.get_connection()
        assert conn is not None
        conn.close()
    
    def test_get_all_categories(self):
        # test fetching categories
        categories = db.get_all_categories()
        assert isinstance(categories, list)
        assert len(categories) > 0
    
    def test_get_categories_by_type(self):
        # test filtering by type
        expense_cats = db.get_categories_by_type('expense')
        income_cats = db.get_categories_by_type('income')
        
        assert len(expense_cats) > 0
        assert len(income_cats) > 0
        
        for cat in expense_cats:
            assert cat['type'] == 'expense'
        
        for cat in income_cats:
            assert cat['type'] == 'income'
    
    def test_get_transactions(self):
        # test transaction retrieval
        transactions = db.get_all_transactions(limit=10)
        assert isinstance(transactions, list)
    
    def test_get_transactions_with_filter(self):
        # test date filtering
        transactions = db.get_all_transactions(
            start_date='2025-11-01',
            end_date='2025-11-30',
            limit=100
        )
        assert isinstance(transactions, list)
    
    def test_get_budgets(self):
        # test budget retrieval
        budgets = db.get_all_budgets()
        assert isinstance(budgets, list)
    
    def test_get_budgets_by_month(self):
        # test month filtering
        budgets = db.get_all_budgets('2025-11')
        assert isinstance(budgets, list)
    
    def test_get_vendors(self):
        # test vendor retrieval
        vendors = db.get_all_vendors()
        assert isinstance(vendors, list)
    
    def test_table_count(self):
        # test row counting
        count = db.get_table_count('transactions')
        assert isinstance(count, int)
        assert count >= 0
    
    def test_execute_raw_query(self):
        # test raw query execution
        result = db.execute_raw_query("SELECT COUNT(*) as cnt FROM categories")
        assert len(result) == 1
        assert 'cnt' in result[0]


class TestBudgetVsActual:
    
    def test_budget_vs_actual(self):
        # test budget comparison
        result = db.get_budget_vs_actual('2025-11')
        assert isinstance(result, list)
        
        if len(result) > 0:
            item = result[0]
            assert 'category_id' in item
            assert 'budget' in item
            assert 'actual' in item
            assert 'pct_used' in item
