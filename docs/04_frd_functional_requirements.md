# Functional Requirements Document

## Document Information

| Field | Value |
|-------|-------|
| Project | SmallBiz Budget and Expense Tracker |
| Version | 1.0 |
| Status | Draft |

---

## 1. Introduction

This document specifies the functional and non-functional requirements for the expense tracking system.

---

## 2. Functional Requirements

### 2.1 Transaction Management

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-001 | System shall allow user to add new income transaction | Must |
| FR-002 | System shall allow user to add new expense transaction | Must |
| FR-003 | Transaction shall include: date, amount, type, category | Must |
| FR-004 | Transaction may include: description, vendor, payment method, notes | Should |
| FR-005 | System shall support currency selection (TRY, USD, EUR) | Should |
| FR-006 | System shall store exchange rate for non-TRY transactions | Should |
| FR-007 | System shall calculate TRY equivalent for all transactions | Should |
| FR-008 | System shall allow user to edit existing transaction | Must |
| FR-009 | System shall allow user to delete transaction | Must |
| FR-010 | System shall display transaction list with filters | Must |
| FR-011 | System shall filter transactions by date range | Must |
| FR-012 | System shall filter transactions by category | Should |
| FR-013 | System shall filter transactions by type (income/expense) | Should |
| FR-014 | System shall sort transactions by date, amount | Should |
| FR-015 | System shall paginate large transaction lists | Could |

### 2.2 Category Management

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-016 | System shall provide predefined expense categories | Must |
| FR-017 | System shall provide predefined income categories | Must |
| FR-018 | Predefined categories shall not be deletable | Must |
| FR-019 | User shall be able to add custom categories | Should |
| FR-020 | User shall be able to deactivate custom categories | Should |
| FR-021 | Category shall have: name, type, description | Must |
| FR-022 | Category shall have optional icon | Could |

### 2.3 Budget Management

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-023 | User shall set monthly budget for any expense category | Must |
| FR-024 | Budget shall specify: category, month, amount | Must |
| FR-025 | System shall display budget vs actual spending | Must |
| FR-026 | System shall calculate remaining budget | Must |
| FR-027 | System shall calculate percentage of budget used | Must |
| FR-028 | System shall display budget status (OK, Warning, Over) | Must |
| FR-029 | User shall be able to modify existing budget | Must |
| FR-030 | User shall be able to copy budget to next month | Could |

### 2.4 Reporting

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-031 | System shall display monthly summary (income, expense, net) | Must |
| FR-032 | System shall display expense breakdown by category | Must |
| FR-033 | System shall display income breakdown by category | Should |
| FR-034 | System shall display spending trend over time | Should |
| FR-035 | System shall display top vendors by spend | Should |
| FR-036 | System shall display budget vs actual comparison | Must |
| FR-037 | Reports shall be filterable by date range | Must |
| FR-038 | Reports shall include charts and visualizations | Should |

### 2.5 Alerts

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-039 | System shall generate alert at 80% budget consumption | Should |
| FR-040 | System shall generate alert when budget exceeded | Must |
| FR-041 | System shall detect spending anomalies | Could |
| FR-042 | Alerts shall be displayed on dashboard | Should |
| FR-043 | User shall be able to dismiss alerts | Should |

### 2.6 Data Import/Export

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-044 | User shall be able to export transactions to CSV | Must |
| FR-045 | User shall be able to import transactions from CSV | Should |
| FR-046 | System shall validate imported data | Should |
| FR-047 | System shall report import errors | Should |
| FR-048 | User shall be able to export reports to CSV | Should |

### 2.7 Dashboard

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-049 | Dashboard shall display key metrics | Must |
| FR-050 | Dashboard shall display recent transactions | Should |
| FR-051 | Dashboard shall display budget status summary | Must |

---

## 3. Non-Functional Requirements

### 3.1 Performance

| ID | Requirement |
|----|-------------|
| NFR-01 | Dashboard shall load within 3 seconds |
| NFR-02 | Transaction save shall complete within 1 second |
| NFR-03 | System shall handle 10,000 transactions without degradation |

### 3.2 Usability

| ID | Requirement |
|----|-------------|
| NFR-04 | Interface shall be usable without training |
| NFR-05 | Common tasks shall require 3 or fewer clicks |
| NFR-06 | Error messages shall be clear and actionable |
| NFR-07 | Interface shall use consistent layout and styling |

### 3.3 Reliability

| ID | Requirement |
|----|-------------|
| NFR-08 | System shall validate data before saving |
| NFR-09 | System shall prevent duplicate submissions |
| NFR-10 | Database shall be backed up via file copy |

### 3.4 Compatibility

| ID | Requirement |
|----|-------------|
| NFR-11 | System shall run on Windows 10+ |
| NFR-12 | System shall run on macOS 11+ |
| NFR-13 | System shall run on Chrome, Firefox, Safari browsers |

### 3.5 Maintainability

| ID | Requirement |
|----|-------------|
| NFR-14 | Code shall follow Python conventions |
| NFR-15 | Database schema shall be documented |
| NFR-16 | Configuration shall be externalized |

---

## 4. Interface Requirements

### 4.1 User Interface

- Web-based interface using Streamlit
- Sidebar navigation between pages
- Forms for data entry
- Tables for data display
- Charts for visualization

### 4.2 Data Interface

- SQLite database file
- CSV files for import/export
- Optional REST API endpoints

---

## 5. Data Requirements

### 5.1 Data Retention

- Transaction history retained indefinitely
- Support for at least 5 years of data

### 5.2 Data Validation

- Required fields enforced
- Amount must be positive
- Date cannot be future
- Category must exist
