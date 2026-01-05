# SQL Reporting Examples

This document provides SQL query examples for common reporting and analysis tasks.

---

## 1. Monthly Summary

Total income, expenses, and net cash flow for a given month.

```sql
SELECT 
    strftime('%Y-%m', transaction_date) AS month,
    SUM(CASE WHEN type = 'income' THEN amount_try ELSE 0 END) AS total_income,
    SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) AS total_expense,
    SUM(CASE WHEN type = 'income' THEN amount_try ELSE -amount_try END) AS net_cashflow,
    COUNT(*) AS transaction_count
FROM transactions
WHERE strftime('%Y-%m', transaction_date) = '2026-01'
GROUP BY strftime('%Y-%m', transaction_date);
```

Sample output:

| month | total_income | total_expense | net_cashflow | transaction_count |
|-------|--------------|---------------|--------------|-------------------|
| 2026-01 | 177700 | 654595 | -476895 | 87 |

---

## 2. Category Breakdown

Spending breakdown by category with percentages.

```sql
SELECT 
    c.name AS category,
    SUM(t.amount_try) AS total_amount,
    COUNT(*) AS transaction_count,
    ROUND(SUM(t.amount_try) * 100.0 / (
        SELECT SUM(amount_try) FROM transactions 
        WHERE type = 'expense' AND strftime('%Y-%m', transaction_date) = '2026-01'
    ), 1) AS pct_of_total
FROM transactions t
JOIN categories c ON t.category_id = c.id
WHERE t.type = 'expense'
    AND strftime('%Y-%m', t.transaction_date) = '2026-01'
GROUP BY c.id, c.name
ORDER BY total_amount DESC;
```

Sample output:

| category | total_amount | transaction_count | pct_of_total |
|----------|--------------|-------------------|--------------|
| Payroll | 53300 | 7 | 8.1 |
| Rent | 25000 | 1 | 3.8 |
| Marketing | 18350 | 8 | 2.8 |

---

## 3. Budget vs Actual

Compare budgeted amounts to actual spending.

```sql
SELECT 
    c.name AS category,
    b.amount AS budget,
    COALESCE(SUM(t.amount_try), 0) AS actual,
    b.amount - COALESCE(SUM(t.amount_try), 0) AS remaining,
    CASE 
        WHEN b.amount = 0 THEN 0
        ELSE ROUND(COALESCE(SUM(t.amount_try), 0) * 100.0 / b.amount, 1)
    END AS pct_used,
    CASE 
        WHEN COALESCE(SUM(t.amount_try), 0) > b.amount THEN 'Over'
        WHEN COALESCE(SUM(t.amount_try), 0) >= b.amount * 0.8 THEN 'Warning'
        ELSE 'OK'
    END AS status
FROM budgets b
JOIN categories c ON c.id = b.category_id
LEFT JOIN transactions t 
    ON t.category_id = b.category_id 
    AND t.type = 'expense'
    AND strftime('%Y-%m', t.transaction_date) = strftime('%Y-%m', b.month)
WHERE strftime('%Y-%m', b.month) = '2026-01'
GROUP BY c.id, c.name, b.amount
ORDER BY pct_used DESC;
```

Sample output:

| category | budget | actual | remaining | pct_used | status |
|----------|--------|--------|-----------|----------|--------|
| Payroll | 45000 | 53300 | -8300 | 118.4 | Over |
| Utilities | 4500 | 4400 | 100 | 97.8 | Warning |
| Marketing | 10000 | 8500 | 1500 | 85.0 | Warning |

---

## 4. Top Vendors

Vendors with highest total spend.

```sql
SELECT 
    COALESCE(v.name, 'Unspecified') AS vendor,
    SUM(t.amount_try) AS total_spend,
    COUNT(*) AS transaction_count,
    MIN(t.transaction_date) AS first_transaction,
    MAX(t.transaction_date) AS last_transaction
FROM transactions t
LEFT JOIN vendors v ON t.vendor_id = v.id
WHERE t.type = 'expense'
GROUP BY v.id, v.name
ORDER BY total_spend DESC
LIMIT 10;
```

---

## 5. Monthly Trend

Income and expense trends over multiple months.

```sql
SELECT 
    strftime('%Y-%m', transaction_date) AS month,
    SUM(CASE WHEN type = 'income' THEN amount_try ELSE 0 END) AS income,
    SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) AS expense,
    SUM(CASE WHEN type = 'income' THEN amount_try ELSE -amount_try END) AS net
FROM transactions
WHERE transaction_date >= date('now', '-6 months')
GROUP BY strftime('%Y-%m', transaction_date)
ORDER BY month;
```

Sample output:

| month | income | expense | net |
|-------|--------|---------|-----|
| 2025-11 | 143900 | 376422 | -232522 |
| 2025-12 | 176000 | 572636 | -396636 |
| 2026-01 | 177700 | 654595 | -476895 |

---

## 6. Uncategorized Expenses

Transactions in "Other" category that need proper categorization.

```sql
SELECT 
    t.id,
    t.transaction_date,
    t.amount,
    t.description,
    v.name AS vendor
FROM transactions t
LEFT JOIN vendors v ON t.vendor_id = v.id
WHERE t.type = 'expense'
    AND (t.category_id IS NULL OR t.category_id = 15)
ORDER BY t.amount DESC;
```

---

## 7. Large Transactions

Transactions above a specified threshold.

```sql
SELECT 
    t.transaction_date,
    t.amount_try,
    c.name AS category,
    t.description,
    v.name AS vendor
FROM transactions t
JOIN categories c ON t.category_id = c.id
LEFT JOIN vendors v ON t.vendor_id = v.id
WHERE t.type = 'expense'
    AND t.amount_try > 5000
ORDER BY t.amount_try DESC;
```

---

## 8. Payment Method Breakdown

Spending distribution by payment method.

```sql
SELECT 
    COALESCE(payment_method, 'Not Specified') AS method,
    COUNT(*) AS count,
    SUM(amount_try) AS total,
    ROUND(SUM(amount_try) * 100.0 / (
        SELECT SUM(amount_try) FROM transactions WHERE type = 'expense'
    ), 1) AS pct
FROM transactions
WHERE type = 'expense'
GROUP BY payment_method
ORDER BY total DESC;
```

---

## 9. Foreign Currency Transactions

Transactions in non-TRY currencies.

```sql
SELECT 
    t.transaction_date,
    t.currency,
    t.amount AS original_amount,
    t.exchange_rate,
    t.amount_try AS try_amount,
    c.name AS category,
    t.description
FROM transactions t
JOIN categories c ON t.category_id = c.id
WHERE t.currency != 'TRY'
ORDER BY t.transaction_date DESC;
```

---

## 10. Month-over-Month Change

Percentage change in spending between months.

```sql
WITH monthly AS (
    SELECT 
        strftime('%Y-%m', transaction_date) AS month,
        SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) AS expense
    FROM transactions
    GROUP BY strftime('%Y-%m', transaction_date)
)
SELECT 
    m1.month,
    m1.expense AS current_expense,
    m2.expense AS previous_expense,
    CASE 
        WHEN m2.expense IS NULL OR m2.expense = 0 THEN NULL
        ELSE ROUND((m1.expense - m2.expense) * 100.0 / m2.expense, 1)
    END AS pct_change
FROM monthly m1
LEFT JOIN monthly m2 
    ON m2.month = strftime('%Y-%m', date(m1.month || '-01', '-1 month'))
ORDER BY m1.month;
```

Sample output:

| month | current_expense | previous_expense | pct_change |
|-------|-----------------|------------------|------------|
| 2025-11 | 376422 | NULL | NULL |
| 2025-12 | 572636 | 376422 | 52.1 |
| 2026-01 | 654595 | 572636 | 14.3 |

---

## Notes

- All amounts in TRY unless specified
- Date format: YYYY-MM-DD
- Category ID 15 = Other Expenses (treated as uncategorized)
- Queries optimized for SQLite syntax
