# Business Requirements Document

## Document Information

| Field | Value |
|-------|-------|
| Project | SmallBiz Budget and Expense Tracker |
| Version | 1.0 |
| Status | Draft |

---

## 1. Executive Summary

This document defines the business requirements for a budget and expense tracking system designed for small businesses. The system will replace manual spreadsheet-based tracking with a unified solution for transaction recording, budget management, and financial reporting.

## 2. Business Objectives

| ID | Objective | Priority |
|----|-----------|----------|
| BO-1 | Reduce monthly close time from weeks to days | High |
| BO-2 | Achieve 85%+ budget adherence rate | High |
| BO-3 | Provide real-time financial visibility | High |
| BO-4 | Reduce manual data entry by 80% | Medium |
| BO-5 | Enable proactive budget management through alerts | Medium |

## 3. Scope

### 3.1 In Scope

- Transaction management (income and expense)
- Category management
- Budget definition and tracking
- Reporting and dashboards
- CSV import/export
- Local SQLite database
- Single-business deployment

### 3.2 Out of Scope

- Multi-tenant architecture
- Bank account integration
- Invoice generation
- Payroll processing
- Mobile application
- Cloud deployment
- User authentication

---

## 4. Current State (As-Is)

### Process Description

1. Employee makes purchase and keeps receipt
2. At end of week or month, enters into personal Excel file
3. Files sent to accountant via email
4. Accountant consolidates data from multiple sources
5. Accountant creates reports manually
6. Owner receives reports 2-3 weeks after month-end

### Current State Issues

| Issue | Description |
|-------|-------------|
| Delayed reporting | Reports available weeks after month-end |
| Data fragmentation | Multiple Excel files, email attachments |
| Inconsistent categorization | Each person uses different categories |
| No budget tracking | Spending compared to budget only retroactively |
| Missing transactions | Receipts lost, entries forgotten |

---

## 5. Future State (To-Be)

### Process Description

1. User enters transaction directly into system
2. System validates and stores with timestamp
3. Dashboard updates immediately
4. System generates alerts at 80% budget threshold
5. Owner can view reports at any time
6. Monthly close completed within 1-2 days

### Expected Benefits

| Benefit | Measurement |
|---------|-------------|
| Faster close | Monthly close in 2 days vs 2-3 weeks |
| Better budget control | 85%+ budget adherence |
| Reduced effort | 80% less manual data entry |
| Improved accuracy | 95%+ expense categorization rate |

---

## 6. Business Rules

| ID | Rule | Description |
|----|------|-------------|
| BR-01 | Transaction amount | Must be positive value |
| BR-02 | Transaction date | Cannot be in future |
| BR-03 | Category required | Each transaction must have category |
| BR-04 | Budget limit | One budget per category per month |
| BR-05 | Alert threshold | Warning at 80%, critical at 100% |
| BR-06 | Currency default | TRY as default currency |
| BR-07 | Exchange rate | Required for non-TRY transactions |
| BR-08 | Fiscal month | Standard calendar month |
| BR-09 | Deletion | Soft delete preferred for audit trail |

---

## 7. Assumptions

| ID | Assumption |
|----|------------|
| A-1 | Single user or small team (no complex access control) |
| A-2 | Internet connectivity not required |
| A-3 | Users have basic computer literacy |
| A-4 | Monthly budget cycles |
| A-5 | Primary currency is TRY |

## 8. Constraints

| ID | Constraint |
|----|------------|
| C-1 | No cloud services |
| C-2 | No paid third-party tools |
| C-3 | Must run on Windows and macOS |
| C-4 | Python-based technology stack |
| C-5 | SQLite database |

## 9. Dependencies

| ID | Dependency |
|----|------------|
| D-1 | Python 3.11+ runtime |
| D-2 | Streamlit library |
| D-3 | Sample data for testing |
| D-4 | Category list definition |

---

## 10. Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| User adoption | Medium | High | Training materials, simple UI |
| Data migration | Low | Medium | CSV import functionality |
| Performance issues | Low | Low | SQLite suitable for small business scale |

---

## 11. Success Metrics

| Metric | Baseline | Target |
|--------|----------|--------|
| Monthly close time | 2-3 weeks | 2 days |
| Budget adherence | Unknown | 85%+ |
| Expense categorization | 60% | 95%+ |
| User satisfaction | N/A | 4/5 rating |

---

## 12. Glossary

| Term | Definition |
|------|------------|
| Transaction | Record of income or expense |
| Category | Classification for transaction grouping |
| Budget | Spending limit for a category in a given month |
| Vendor | Supplier or payee for transactions |
| TRY | Turkish Lira currency code |
| FX | Foreign exchange (non-TRY currencies) |
