# analytics module for reporting and insights

import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from . import db


def monthly_summary(month: str = None) -> Dict:
    # calculates monthly totals for income, expense, net
    if month is None:
        month = datetime.now().strftime('%Y-%m')
    
    query = """
        SELECT 
            SUM(CASE WHEN type = 'income' THEN amount_try ELSE 0 END) as total_income,
            SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) as total_expense,
            COUNT(*) as transaction_count
        FROM transactions
        WHERE strftime('%Y-%m', transaction_date) = ?
    """
    
    result = db.execute_raw_query(query, (month,))
    
    if result:
        row = result[0]
        total_income = row.get('total_income', 0) or 0
        total_expense = row.get('total_expense', 0) or 0
        return {
            'month': month,
            'total_income': float(total_income),
            'total_expense': float(total_expense),
            'net_cashflow': float(total_income - total_expense),
            'transaction_count': row.get('transaction_count', 0) or 0
        }
    
    return {
        'month': month,
        'total_income': 0.0,
        'total_expense': 0.0,
        'net_cashflow': 0.0,
        'transaction_count': 0
    }


def category_breakdown(month: str = None, tx_type: str = 'expense') -> List[Dict]:
    # returns spending breakdown by category
    if month is None:
        month = datetime.now().strftime('%Y-%m')
    
    query = """
        SELECT 
            c.name as category,
            c.icon,
            SUM(t.amount_try) as amount,
            COUNT(*) as count
        FROM transactions t
        JOIN categories c ON t.category_id = c.id
        WHERE strftime('%Y-%m', t.transaction_date) = ?
        AND t.type = ?
        GROUP BY c.id, c.name, c.icon
        ORDER BY amount DESC
    """
    
    results = db.execute_raw_query(query, (month, tx_type))
    
    # calculate percentages
    total = sum(row.get('amount', 0) or 0 for row in results)
    
    breakdown = []
    for row in results:
        amount = row.get('amount', 0) or 0
        breakdown.append({
            'category': row['category'],
            'icon': row.get('icon', ''),
            'amount': float(amount),
            'count': row.get('count', 0),
            'percentage': round((amount / total * 100) if total > 0 else 0, 1)
        })
    
    return breakdown


def budget_vs_actual(month: str = None) -> List[Dict]:
    # compares budget to actual spending
    if month is None:
        month = datetime.now().strftime('%Y-%m')
    
    results = db.get_budget_vs_actual(month)
    
    # add status labels
    for row in results:
        pct = row.get('pct_used', 0) or 0
        if pct >= 100:
            row['status'] = 'over'
            row['status_label'] = 'Over'
        elif pct >= 80:
            row['status'] = 'warning'
            row['status_label'] = 'Warning'
        else:
            row['status'] = 'ok'
            row['status_label'] = 'OK'
    
    return results


def trend_analysis(months: int = 6) -> pd.DataFrame:
    # analyzes spending trends over multiple months
    query = """
        SELECT 
            strftime('%Y-%m', transaction_date) as month,
            SUM(CASE WHEN type = 'income' THEN amount_try ELSE 0 END) as income,
            SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) as expense,
            SUM(CASE WHEN type = 'income' THEN amount_try ELSE -amount_try END) as net
        FROM transactions
        WHERE transaction_date >= date('now', ?)
        GROUP BY strftime('%Y-%m', transaction_date)
        ORDER BY month
    """
    
    results = db.execute_raw_query(query, (f'-{months} months',))
    
    if not results:
        return pd.DataFrame(columns=['month', 'income', 'expense', 'net'])
    
    df = pd.DataFrame(results)
    
    # month over month change
    if len(df) > 1:
        df['expense_change'] = df['expense'].pct_change() * 100
        df['income_change'] = df['income'].pct_change() * 100
    else:
        df['expense_change'] = 0
        df['income_change'] = 0
    
    return df


def top_vendors(month: str = None, limit: int = 10) -> List[Dict]:
    # returns top vendors by spend
    query = """
        SELECT 
            COALESCE(v.name, 'Unspecified') as vendor,
            SUM(t.amount_try) as amount,
            COUNT(*) as count
        FROM transactions t
        LEFT JOIN vendors v ON t.vendor_id = v.id
        WHERE t.type = 'expense'
    """
    params = []
    
    if month:
        query += " AND strftime('%Y-%m', t.transaction_date) = ?"
        params.append(month)
    
    query += """
        GROUP BY v.id, v.name
        ORDER BY amount DESC
        LIMIT ?
    """
    params.append(limit)
    
    return db.execute_raw_query(query, tuple(params))


def anomaly_detection(threshold_pct: float = 50.0) -> List[Dict]:
    # detects unusual spending patterns
    current_month = datetime.now().strftime('%Y-%m')
    
    query = """
        WITH category_avg AS (
            SELECT 
                category_id,
                AVG(monthly_total) as avg_monthly
            FROM (
                SELECT 
                    category_id,
                    strftime('%Y-%m', transaction_date) as month,
                    SUM(amount_try) as monthly_total
                FROM transactions
                WHERE type = 'expense'
                    AND transaction_date >= date('now', '-4 months')
                    AND strftime('%Y-%m', transaction_date) != ?
                GROUP BY category_id, strftime('%Y-%m', transaction_date)
            )
            GROUP BY category_id
        ),
        current_month AS (
            SELECT 
                category_id,
                SUM(amount_try) as current_total
            FROM transactions
            WHERE type = 'expense'
                AND strftime('%Y-%m', transaction_date) = ?
            GROUP BY category_id
        )
        SELECT 
            c.name as category,
            c.icon,
            COALESCE(cm.current_total, 0) as current,
            COALESCE(ca.avg_monthly, 0) as average,
            CASE 
                WHEN COALESCE(ca.avg_monthly, 0) = 0 THEN 0
                ELSE ROUND((cm.current_total - ca.avg_monthly) * 100.0 / ca.avg_monthly, 1)
            END as deviation_pct
        FROM categories c
        LEFT JOIN category_avg ca ON ca.category_id = c.id
        LEFT JOIN current_month cm ON cm.category_id = c.id
        WHERE c.type = 'expense'
            AND cm.current_total IS NOT NULL
            AND ca.avg_monthly IS NOT NULL
            AND ca.avg_monthly > 0
            AND ((cm.current_total - ca.avg_monthly) * 100.0 / ca.avg_monthly) > ?
        ORDER BY deviation_pct DESC
    """
    
    results = db.execute_raw_query(query, (current_month, current_month, threshold_pct))
    
    anomalies = []
    for row in results:
        deviation = row.get('deviation_pct', 0) or 0
        if deviation >= 100:
            severity = 'critical'
            label = 'Critical'
        elif deviation >= 50:
            severity = 'warning'
            label = 'Warning'
        else:
            severity = 'info'
            label = 'Info'
        
        anomalies.append({
            'category': row['category'],
            'icon': row.get('icon', ''),
            'current': float(row.get('current', 0) or 0),
            'average': float(row.get('average', 0) or 0),
            'deviation_pct': float(deviation),
            'severity': severity,
            'label': label
        })
    
    return anomalies


def cashflow_forecast(months_ahead: int = 1) -> Dict:
    # simple forecast based on 3 month average
    query = """
        SELECT 
            AVG(income) as avg_income,
            AVG(expense) as avg_expense
        FROM (
            SELECT 
                strftime('%Y-%m', transaction_date) as month,
                SUM(CASE WHEN type = 'income' THEN amount_try ELSE 0 END) as income,
                SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) as expense
            FROM transactions
            WHERE transaction_date >= date('now', '-3 months')
            GROUP BY strftime('%Y-%m', transaction_date)
        )
    """
    
    result = db.execute_raw_query(query)
    
    if result:
        row = result[0]
        avg_income = float(row.get('avg_income', 0) or 0)
        avg_expense = float(row.get('avg_expense', 0) or 0)
        
        return {
            'months_ahead': months_ahead,
            'projected_income': avg_income * months_ahead,
            'projected_expense': avg_expense * months_ahead,
            'projected_net': (avg_income - avg_expense) * months_ahead,
            'monthly_avg_income': avg_income,
            'monthly_avg_expense': avg_expense
        }
    
    return {
        'months_ahead': months_ahead,
        'projected_income': 0,
        'projected_expense': 0,
        'projected_net': 0,
        'monthly_avg_income': 0,
        'monthly_avg_expense': 0
    }


def data_quality_report() -> Dict:
    # returns data quality metrics
    total_query = "SELECT COUNT(*) as total FROM transactions"
    uncategorized_query = """
        SELECT COUNT(*) as count FROM transactions 
        WHERE category_id IS NULL OR category_id = 15
    """
    no_vendor_query = """
        SELECT COUNT(*) as count FROM transactions 
        WHERE vendor_id IS NULL AND type = 'expense'
    """
    no_description_query = """
        SELECT COUNT(*) as count FROM transactions 
        WHERE description IS NULL OR description = ''
    """
    
    total = db.execute_raw_query(total_query)[0]['total']
    uncategorized = db.execute_raw_query(uncategorized_query)[0]['count']
    no_vendor = db.execute_raw_query(no_vendor_query)[0]['count']
    no_description = db.execute_raw_query(no_description_query)[0]['count']
    
    return {
        'total_transactions': total,
        'uncategorized': uncategorized,
        'uncategorized_pct': round((uncategorized / total * 100) if total > 0 else 0, 1),
        'no_vendor': no_vendor,
        'no_vendor_pct': round((no_vendor / total * 100) if total > 0 else 0, 1),
        'no_description': no_description,
        'no_description_pct': round((no_description / total * 100) if total > 0 else 0, 1),
        'overall_quality': round(100 - (uncategorized / total * 100) if total > 0 else 100, 1)
    }


if __name__ == '__main__':
    # test analytics
    print("testing analytics...")
    
    try:
        summary = monthly_summary()
        print(f"income: {summary['total_income']}")
        print(f"expense: {summary['total_expense']}")
        print(f"net: {summary['net_cashflow']}")
    except Exception as e:
        print(f"error: {e}")
