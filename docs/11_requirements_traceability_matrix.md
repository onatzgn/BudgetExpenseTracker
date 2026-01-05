# Requirements Traceability Matrix

This document maps business objectives to requirements, user stories, and test cases.

---

## Traceability Overview

```
Business Objective -> Business Requirement -> Functional Requirement -> User Story -> Test Case
```

---

## Matrix

### BO-1: Reduce Monthly Close Time

| Business Req | Functional Req | User Story | Test Case |
|--------------|----------------|------------|-----------|
| BR-01 | FR-001, FR-002 | US-01, US-02 | TC-01, TC-02 |
| BR-02 | FR-008, FR-009 | US-03, US-04 | TC-03, TC-04 |
| BR-03 | FR-044, FR-045 | US-13, US-14 | TC-21, TC-22 |

Related Features:
- Quick transaction entry
- Edit and delete capability
- CSV import for bulk data

---

### BO-2: Achieve Budget Adherence

| Business Req | Functional Req | User Story | Test Case |
|--------------|----------------|------------|-----------|
| BR-04 | FR-023, FR-024 | US-07 | TC-10, TC-11 |
| BR-05 | FR-025, FR-026, FR-027 | US-08 | TC-12, TC-13 |
| BR-06 | FR-039, FR-040 | US-09, US-17 | TC-14, TC-15 |

Related Features:
- Budget setup
- Budget vs actual tracking
- Threshold alerts

---

### BO-3: Real-Time Financial Visibility

| Business Req | Functional Req | User Story | Test Case |
|--------------|----------------|------------|-----------|
| BR-07 | FR-031, FR-032 | US-10, US-11 | TC-16, TC-17 |
| BR-08 | FR-034 | US-12 | TC-18 |
| BR-09 | FR-049, FR-050, FR-051 | US-15 | TC-19, TC-20 |

Related Features:
- Monthly summary
- Category breakdown
- Trend analysis
- Dashboard

---

### BO-4: Reduce Manual Data Entry

| Business Req | Functional Req | User Story | Test Case |
|--------------|----------------|------------|-----------|
| BR-10 | FR-016, FR-017 | - | TC-05 |
| BR-11 | FR-003, FR-004 | US-01 | TC-06 |
| BR-12 | FR-045, FR-046 | US-14 | TC-22 |

Related Features:
- Predefined categories
- Optional fields with defaults
- CSV import

---

## Detailed Mapping

### Functional Requirements to User Stories

| FR ID | Requirement | User Story |
|-------|-------------|------------|
| FR-001 | Add income transaction | US-02 |
| FR-002 | Add expense transaction | US-01 |
| FR-003 | Transaction includes date, amount, type, category | US-01, US-02 |
| FR-008 | Edit transaction | US-03 |
| FR-009 | Delete transaction | US-04 |
| FR-011 | Filter by date range | US-05 |
| FR-012 | Filter by category | US-06 |
| FR-023 | Set monthly budget | US-07 |
| FR-025 | Display budget vs actual | US-08 |
| FR-031 | Monthly summary | US-10 |
| FR-032 | Category breakdown | US-11 |
| FR-034 | Spending trend | US-12 |
| FR-039 | Alert at 80% budget | US-09 |
| FR-044 | Export to CSV | US-13 |
| FR-045 | Import from CSV | US-14 |
| FR-049 | Dashboard metrics | US-15 |

---

### User Stories to Test Cases

| User Story | Test Cases |
|------------|------------|
| US-01 | TC-01, TC-06 |
| US-02 | TC-02 |
| US-03 | TC-03 |
| US-04 | TC-04 |
| US-05 | TC-07 |
| US-06 | TC-08 |
| US-07 | TC-10, TC-11 |
| US-08 | TC-12, TC-13 |
| US-09 | TC-14, TC-15 |
| US-10 | TC-16 |
| US-11 | TC-17 |
| US-12 | TC-18 |
| US-13 | TC-21 |
| US-14 | TC-22 |
| US-15 | TC-19, TC-20 |

---

## Coverage Summary

| Artifact | Total | Covered | Coverage |
|----------|-------|---------|----------|
| Business Objectives | 4 | 4 | 100% |
| Business Requirements | 12 | 12 | 100% |
| Functional Requirements | 51 | 35 | 69% |
| User Stories | 17 | 17 | 100% |
| Test Cases | 27 | 27 | 100% |

Note: Not all functional requirements have dedicated test cases. Some are tested implicitly through user story tests.

---

## Gap Analysis

Requirements without direct test coverage:

| FR ID | Requirement | Reason |
|-------|-------------|--------|
| FR-015 | Pagination | Tested implicitly with large datasets |
| FR-019 | Add custom categories | Lower priority for initial testing |
| FR-022 | Category icons | UI enhancement, not critical |
| FR-030 | Copy budget to next month | Future enhancement |

These gaps are acceptable for MVP scope.
