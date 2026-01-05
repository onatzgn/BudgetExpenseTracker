# KPIs and Success Metrics

This document defines key performance indicators for measuring system success.

---

## KPI Overview

| ID | KPI | Target | Measurement Method |
|----|-----|--------|-------------------|
| KPI-1 | Monthly close time | 2 days | Track close date vs month-end |
| KPI-2 | Budget adherence rate | 85%+ | Categories within budget / total |
| KPI-3 | Expense categorization rate | 95%+ | Categorized / total transactions |
| KPI-4 | User adoption | 90% | Active users / total users |
| KPI-5 | Data entry time | Under 2 min | Average time per transaction |
| KPI-6 | Report generation time | Under 5 sec | Dashboard load time |

---

## KPI Details

### KPI-1: Monthly Close Time

Definition: Days between month-end and completed financial close.

| Metric | Current | Target |
|--------|---------|--------|
| Close time | 14-21 days | 2 days |

Measurement:
- Track date of last transaction entry for each month
- Track date reports are finalized
- Calculate difference

SQL Query:
```sql
SELECT 
    strftime('%Y-%m', transaction_date) as month,
    MAX(created_at) as last_entry_date,
    julianday(MAX(created_at)) - julianday(date(transaction_date, 'start of month', '+1 month')) as days_after_month_end
FROM transactions
GROUP BY strftime('%Y-%m', transaction_date);
```

---

### KPI-2: Budget Adherence Rate

Definition: Percentage of category budgets not exceeded.

| Metric | Current | Target |
|--------|---------|--------|
| Adherence | Unknown | 85%+ |

Calculation:
```
adherence_rate = (categories_within_budget / categories_with_budget) * 100
```

SQL Query:
```sql
SELECT 
    COUNT(CASE WHEN actual <= budget THEN 1 END) as within_budget,
    COUNT(*) as total_budgeted,
    ROUND(COUNT(CASE WHEN actual <= budget THEN 1 END) * 100.0 / COUNT(*), 1) as adherence_rate
FROM (
    SELECT 
        b.category_id,
        b.amount as budget,
        COALESCE(SUM(t.amount_try), 0) as actual
    FROM budgets b
    LEFT JOIN transactions t ON t.category_id = b.category_id
        AND t.type = 'expense'
        AND strftime('%Y-%m', t.transaction_date) = strftime('%Y-%m', b.month)
    GROUP BY b.id, b.category_id, b.amount
);
```

---

### KPI-3: Expense Categorization Rate

Definition: Percentage of expenses with proper category assignment.

| Metric | Current | Target |
|--------|---------|--------|
| Rate | ~60% | 95%+ |

SQL Query:
```sql
SELECT 
    COUNT(CASE WHEN category_id IS NOT NULL AND category_id != 15 THEN 1 END) as categorized,
    COUNT(*) as total,
    ROUND(COUNT(CASE WHEN category_id IS NOT NULL AND category_id != 15 THEN 1 END) * 100.0 / COUNT(*), 1) as rate
FROM transactions
WHERE type = 'expense';
```

Note: Category ID 15 is "Other Expenses" - treated as uncategorized for this metric.

---

### KPI-4: User Adoption

Definition: Percentage of team members actively using the system.

| Metric | Current | Target |
|--------|---------|--------|
| Adoption | N/A | 90%+ |

Measurement:
- Count distinct users with transactions in past 30 days
- Compare to total registered users

SQL Query:
```sql
SELECT 
    (SELECT COUNT(DISTINCT user_id) FROM transactions 
     WHERE created_at >= date('now', '-30 days')) as active_users,
    (SELECT COUNT(*) FROM users WHERE is_active = 1) as total_users,
    ROUND(
        (SELECT COUNT(DISTINCT user_id) FROM transactions 
         WHERE created_at >= date('now', '-30 days')) * 100.0 /
        (SELECT COUNT(*) FROM users WHERE is_active = 1), 1
    ) as adoption_rate;
```

---

### KPI-5: Data Entry Time

Definition: Average time to enter a transaction.

| Metric | Current | Target |
|--------|---------|--------|
| Time | 5-10 min | Under 2 min |

Measurement:
- User testing with stopwatch
- Estimated from form field count

---

### KPI-6: Report Generation Time

Definition: Time from request to displayed report.

| Metric | Current | Target |
|--------|---------|--------|
| Load time | N/A | Under 5 sec |

Measurement:
- Browser developer tools
- Performance monitoring

---

## Measurement Schedule

| KPI | Frequency | Responsible |
|-----|-----------|-------------|
| KPI-1 | Monthly | Accountant |
| KPI-2 | Monthly | Owner |
| KPI-3 | Monthly | Accountant |
| KPI-4 | Monthly | Owner |
| KPI-5 | Quarterly | Owner |
| KPI-6 | Weekly | System |

---

## Dashboard Indicators

Suggested dashboard display for each KPI:

| KPI | Display Type | Thresholds |
|-----|--------------|------------|
| Close time | Number with trend | Green: 0-2, Yellow: 3-5, Red: 6+ |
| Budget adherence | Percentage gauge | Green: 85%+, Yellow: 70-84%, Red: <70% |
| Categorization | Percentage bar | Green: 95%+, Yellow: 80-94%, Red: <80% |
| Adoption | User count | Green: 90%+, Yellow: 70-89%, Red: <70% |
| Entry time | Not displayed | Periodic review only |
| Load time | Not displayed | Periodic review only |
