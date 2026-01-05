# Test Plan and UAT

This document defines the testing strategy, test cases, and user acceptance testing scenarios.

---

## 1. Test Strategy

### Scope

| In Scope | Out of Scope |
|----------|--------------|
| Functional testing | Performance testing |
| Data validation | Security testing |
| UI testing | Load testing |
| Integration testing | Mobile testing |

### Approach

- Manual testing for all test cases
- SQL queries for data verification
- Browser testing (Chrome, Firefox, Safari)

### Environment

- Local development machine
- Python 3.11+
- SQLite with sample data
- Streamlit running locally

---

## 2. Test Cases

### Transaction Management

| TC ID | Description | Steps | Expected Result |
|-------|-------------|-------|-----------------|
| TC-01 | Add expense transaction | 1. Go to Transactions 2. Click Add 3. Enter: Date=today, Amount=500, Type=Expense, Category=Office Supplies 4. Save | Transaction saved, appears in list |
| TC-02 | Add income transaction | 1. Add transaction 2. Select Type=Income 3. Enter Amount=10000, Category=Sales 4. Save | Transaction saved as income |
| TC-03 | Edit transaction amount | 1. Find existing transaction 2. Edit 3. Change amount from 500 to 550 4. Save | Amount updated, totals recalculated |
| TC-04 | Delete transaction | 1. Select transaction 2. Delete 3. Confirm | Transaction removed from list |
| TC-05 | Validation - negative amount | 1. Add transaction 2. Enter Amount=-100 3. Save | Error message, not saved |
| TC-06 | Validation - future date | 1. Add transaction 2. Enter future date 3. Save | Error message, not saved |
| TC-07 | Filter by date range | 1. Set Start=2026-01-01, End=2026-01-31 2. Apply | Only January 2026 transactions shown |
| TC-08 | Filter by category | 1. Select Category=Marketing 2. Apply | Only Marketing transactions shown |
| TC-09 | Filter by type | 1. Select Type=Expense 2. Apply | Only expense transactions shown |

### Budget Management

| TC ID | Description | Steps | Expected Result |
|-------|-------------|-------|-----------------|
| TC-10 | Create budget | 1. Go to Budgets 2. Select Category=Marketing 3. Select Month=Jan 2026 4. Enter Amount=10000 5. Save | Budget created |
| TC-11 | Update existing budget | 1. Find existing budget 2. Change amount 3. Save | Budget updated |
| TC-12 | Budget status - under | Given: Budget=10000, Actual=5000 | Status=OK, Remaining=5000, Used=50% |
| TC-13 | Budget status - warning | Given: Budget=10000, Actual=8500 | Status=Warning, Used=85% |
| TC-14 | Budget status - over | Given: Budget=10000, Actual=12000 | Status=Over, Used=120% |
| TC-15 | Budget alert displayed | Given: Spending exceeds 80% of budget | Alert visible on dashboard |

### Reporting

| TC ID | Description | Steps | Expected Result |
|-------|-------------|-------|-----------------|
| TC-16 | Monthly summary | 1. Go to Reports 2. Select Jan 2026 | Shows total income, expense, net |
| TC-17 | Category breakdown | 1. View category breakdown | Categories listed with amounts and percentages |
| TC-18 | Trend analysis | 1. View 6-month trend | Chart shows monthly totals |
| TC-19 | Dashboard loads | 1. Open application | Dashboard displays within 3 seconds |
| TC-20 | Dashboard data correct | 1. Open dashboard | Metrics match database totals |

### Import/Export

| TC ID | Description | Steps | Expected Result |
|-------|-------------|-------|-----------------|
| TC-21 | Export to CSV | 1. Go to Transactions 2. Click Export | CSV file downloads with data |
| TC-22 | Import from CSV | 1. Upload valid CSV 2. Import | Records created, count displayed |
| TC-23 | Import invalid CSV | 1. Upload CSV with errors | Errors reported, valid rows imported |

### Multi-Currency

| TC ID | Description | Steps | Expected Result |
|-------|-------------|-------|-----------------|
| TC-24 | USD transaction | 1. Add transaction 2. Currency=USD 3. Amount=100 4. Rate=32.50 | TRY amount=3250 calculated |
| TC-25 | EUR transaction | 1. Add transaction 2. Currency=EUR 3. Amount=100 4. Rate=35.00 | TRY amount=3500 calculated |

### Category Management

| TC ID | Description | Steps | Expected Result |
|-------|-------------|-------|-----------------|
| TC-26 | View categories | 1. Check category dropdown | All predefined categories shown |
| TC-27 | Add custom category | 1. Add category with Type=Expense 2. Save | Category added, available in dropdowns |

---

## 3. Test Data

### Sample Transactions for Testing

| Date | Amount | Type | Category | Description |
|------|--------|------|----------|-------------|
| 2026-01-15 | 500 | Expense | Office Supplies | Test expense 1 |
| 2026-01-16 | 10000 | Income | Sales | Test income 1 |
| 2026-01-17 | 2500 | Expense | Marketing | Test expense 2 |
| 2026-01-18 | 100 USD | Expense | Software | FX test |

### Budget Test Data

| Category | Month | Amount |
|----------|-------|--------|
| Marketing | 2026-01 | 10000 |
| Office Supplies | 2026-01 | 2000 |

---

## 4. User Acceptance Testing

### UAT Overview

| Phase | Duration | Participants |
|-------|----------|--------------|
| Preparation | 1 day | BA, Developers |
| Execution | 3 days | End users |
| Sign-off | 1 day | Stakeholders |

### UAT Scenarios by Persona

#### Owner Ozan

Scenario 1: Weekly Financial Check
1. Open dashboard
2. Review current month summary
3. Check budget status for each category
4. Identify any alerts or anomalies
5. Export summary for records

Expected: Complete review in under 5 minutes

Scenario 2: End of Month Analysis
1. Open Reports
2. View monthly summary
3. Review category breakdown
4. Compare to previous month
5. Identify top spending categories

Expected: All data accurate and accessible

#### Accountant Ayse

Scenario 1: Daily Transaction Entry
1. Open Transactions
2. Add 5-10 transactions from receipts
3. Verify each saves correctly
4. Check totals update

Expected: Each entry under 2 minutes

Scenario 2: Month-End Close
1. Review all transactions for month
2. Verify no missing entries
3. Correct any categorization errors
4. Export final report
5. Archive CSV

Expected: Close completed in 1-2 days

#### Operations Manager Mert

Scenario 1: Budget Check Before Purchase
1. Open Budgets
2. Check Marketing budget status
3. Verify sufficient remaining budget
4. Approve or defer purchase

Expected: Answer in under 1 minute

Scenario 2: Vendor Analysis
1. Open Reports
2. View top vendors
3. Identify opportunities for negotiation

Expected: Clear vendor spend visibility

---

## 5. Defect Management

### Severity Levels

| Level | Description | Response |
|-------|-------------|----------|
| Critical | System unusable | Fix immediately |
| High | Major function broken | Fix within 1 day |
| Medium | Function works with workaround | Fix within 1 week |
| Low | Minor issue or cosmetic | Fix in next release |

### Defect Template

- ID
- Summary
- Steps to reproduce
- Expected result
- Actual result
- Severity
- Status

---

## 6. Exit Criteria

Testing complete when:
- All Critical and High severity defects resolved
- 100% of Must Have requirements tested
- UAT sign-off from Owner persona
- No data integrity issues
