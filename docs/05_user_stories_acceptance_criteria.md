# User Stories and Acceptance Criteria

## Overview

This document contains user stories organized by feature area. Each story includes priority (MoSCoW), story points, and acceptance criteria in Gherkin format.

---

## Transaction Management

### US-01: Add expense transaction

**As a** business owner  
**I want to** record an expense transaction  
**So that** I can track where money is spent

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 3 |
| Related Requirements | FR-002, FR-003 |

**Acceptance Criteria:**

```gherkin
Given I am on the transactions page
When I click "Add Transaction"
And I select type "Expense"
And I enter amount "500"
And I select category "Office Supplies"
And I enter date "2026-01-15"
And I click "Save"
Then the transaction is saved
And I see a success message
And the transaction appears in the list
```

---

### US-02: Add income transaction

**As a** business owner  
**I want to** record income  
**So that** I can see total revenue

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 2 |
| Related Requirements | FR-001, FR-003 |

**Acceptance Criteria:**

```gherkin
Given I am on the transactions page
When I add a transaction with type "Income"
And I enter amount "10000"
And I select category "Sales Revenue"
Then the transaction is saved as income
And it appears in the income total
```

---

### US-03: Edit transaction

**As a** bookkeeper  
**I want to** edit an existing transaction  
**So that** I can correct mistakes

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 2 |
| Related Requirements | FR-008 |

**Acceptance Criteria:**

```gherkin
Given a transaction exists with amount "500"
When I edit the transaction
And I change amount to "550"
And I save
Then the transaction shows amount "550"
And the totals are recalculated
```

---

### US-04: Delete transaction

**As a** bookkeeper  
**I want to** delete a transaction  
**So that** I can remove erroneous entries

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 1 |
| Related Requirements | FR-009 |

**Acceptance Criteria:**

```gherkin
Given a transaction exists
When I delete the transaction
Then the transaction is removed from the list
And the totals are recalculated
```

---

### US-05: Filter transactions by date

**As a** bookkeeper  
**I want to** filter transactions by date range  
**So that** I can focus on a specific period

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 2 |
| Related Requirements | FR-011 |

**Acceptance Criteria:**

```gherkin
Given transactions exist for multiple months
When I set start date "2026-01-01"
And I set end date "2026-01-31"
Then only January 2026 transactions are displayed
```

---

### US-06: Filter by category

**As an** operations manager  
**I want to** filter transactions by category  
**So that** I can see spending in specific areas

| Attribute | Value |
|-----------|-------|
| Priority | Should |
| Story Points | 2 |
| Related Requirements | FR-012 |

**Acceptance Criteria:**

```gherkin
Given transactions exist in multiple categories
When I select category filter "Marketing"
Then only Marketing transactions are displayed
```

---

## Budget Management

### US-07: Set monthly budget

**As a** business owner  
**I want to** set a monthly budget for a category  
**So that** I can control spending

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 3 |
| Related Requirements | FR-023, FR-024 |

**Acceptance Criteria:**

```gherkin
Given I am on the budgets page
When I select category "Marketing"
And I select month "January 2026"
And I enter amount "10000"
And I save
Then the budget is created
And it appears in the budget list
```

---

### US-08: View budget status

**As a** business owner  
**I want to** see budget vs actual spending  
**So that** I know if we are on track

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 3 |
| Related Requirements | FR-025, FR-026, FR-027 |

**Acceptance Criteria:**

```gherkin
Given a budget of 10000 exists for Marketing
And 7500 has been spent on Marketing
When I view the budget status
Then I see budget "10000"
And I see actual "7500"
And I see remaining "2500"
And I see percentage "75%"
```

---

### US-09: Budget warning

**As a** business owner  
**I want to** see a warning when approaching budget limit  
**So that** I can take action before overspending

| Attribute | Value |
|-----------|-------|
| Priority | Should |
| Story Points | 2 |
| Related Requirements | FR-039, FR-028 |

**Acceptance Criteria:**

```gherkin
Given a budget of 10000 exists for Marketing
And 8500 has been spent on Marketing
When I view the budget status
Then the status shows "Warning"
And the percentage shows "85%"
```

---

## Reporting

### US-10: Monthly summary

**As a** business owner  
**I want to** see a monthly summary  
**So that** I understand overall performance

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 3 |
| Related Requirements | FR-031 |

**Acceptance Criteria:**

```gherkin
Given transactions exist for January 2026
When I view the monthly summary for January 2026
Then I see total income
And I see total expense
And I see net cash flow
```

---

### US-11: Category breakdown

**As a** business owner  
**I want to** see spending by category  
**So that** I can identify major cost areas

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 3 |
| Related Requirements | FR-032 |

**Acceptance Criteria:**

```gherkin
Given expense transactions exist in multiple categories
When I view the category breakdown
Then I see each category with its total
And I see percentage of total spending
And categories are ordered by amount
```

---

### US-12: Trend analysis

**As a** business owner  
**I want to** see spending trends over time  
**So that** I can identify patterns

| Attribute | Value |
|-----------|-------|
| Priority | Should |
| Story Points | 5 |
| Related Requirements | FR-034 |

**Acceptance Criteria:**

```gherkin
Given transactions exist for 6 months
When I view the trend report
Then I see monthly totals for each month
And I see a line chart showing the trend
```

---

## Data Import/Export

### US-13: Export transactions

**As a** bookkeeper  
**I want to** export transactions to CSV  
**So that** I can use data in other tools

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 2 |
| Related Requirements | FR-044 |

**Acceptance Criteria:**

```gherkin
Given transactions exist
When I click "Export to CSV"
Then a CSV file is downloaded
And the file contains all visible transactions
And columns include date, amount, category, description
```

---

### US-14: Import transactions

**As a** bookkeeper  
**I want to** import transactions from CSV  
**So that** I can migrate existing data

| Attribute | Value |
|-----------|-------|
| Priority | Should |
| Story Points | 5 |
| Related Requirements | FR-045, FR-046, FR-047 |

**Acceptance Criteria:**

```gherkin
Given I have a CSV file with transactions
When I upload the file
Then the system validates the data
And valid records are imported
And errors are reported for invalid records
```

---

## Dashboard

### US-15: View dashboard

**As a** business owner  
**I want to** see key metrics on a dashboard  
**So that** I get a quick overview

| Attribute | Value |
|-----------|-------|
| Priority | Must |
| Story Points | 5 |
| Related Requirements | FR-049, FR-050, FR-051 |

**Acceptance Criteria:**

```gherkin
Given I open the application
When the dashboard loads
Then I see total income for current month
And I see total expense for current month
And I see net cash flow
And I see recent transactions
And I see budget status summary
```

---

## Multi-Currency

### US-16: Record foreign currency transaction

**As a** bookkeeper  
**I want to** record transactions in foreign currency  
**So that** I can track international expenses

| Attribute | Value |
|-----------|-------|
| Priority | Should |
| Story Points | 3 |
| Related Requirements | FR-005, FR-006, FR-007 |

**Acceptance Criteria:**

```gherkin
Given I am adding a transaction
When I select currency "USD"
And I enter amount "100"
And I enter exchange rate "32.50"
Then the TRY equivalent is calculated as "3250"
And both amounts are stored
```

---

## Alerts

### US-17: View alerts

**As a** business owner  
**I want to** see alerts about budget issues  
**So that** I can take corrective action

| Attribute | Value |
|-----------|-------|
| Priority | Should |
| Story Points | 3 |
| Related Requirements | FR-041, FR-042 |

**Acceptance Criteria:**

```gherkin
Given Marketing spending exceeds average by 50%
When I view the dashboard
Then I see an alert about Marketing spending
And the alert shows the deviation percentage
```

---

## Summary

| Priority | Count |
|----------|-------|
| Must | 10 |
| Should | 7 |
| Could | 0 |
| Won't | 0 |

| Feature Area | Story Count |
|--------------|-------------|
| Transaction Management | 6 |
| Budget Management | 3 |
| Reporting | 3 |
| Data Import/Export | 2 |
| Dashboard | 1 |
| Multi-Currency | 1 |
| Alerts | 1 |
