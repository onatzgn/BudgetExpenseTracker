# Data Dictionary

This document defines all data entities, attributes, and business rules.

---

## Entity Overview

| Entity | Description | Record Volume |
|--------|-------------|---------------|
| users | System users | 1-10 |
| categories | Transaction categories | 20-50 |
| transactions | Income and expense records | 1000+ per year |
| budgets | Monthly category budgets | 100+ per year |
| vendors | Suppliers and payees | 50-200 |
| tags | Transaction labels | 10-30 |
| transaction_tags | Tag assignments | Variable |
| alerts | System notifications | Variable |

---

## Entity: users

System users with role-based access.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | INTEGER | Yes | Primary key, auto-increment |
| username | VARCHAR(50) | Yes | Unique login name |
| email | VARCHAR(100) | Yes | Unique email address |
| password_hash | VARCHAR(255) | Yes | Hashed password |
| full_name | VARCHAR(100) | Yes | Display name |
| role | VARCHAR(20) | Yes | User role |
| is_active | BOOLEAN | Yes | Account status, default true |
| created_at | DATETIME | Yes | Record creation timestamp |
| updated_at | DATETIME | Yes | Last update timestamp |

Constraints:
- username must be unique
- email must be unique
- role must be one of: owner, accountant, ops_manager, employee

---

## Entity: categories

Transaction classification categories.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | INTEGER | Yes | Primary key |
| name | VARCHAR(50) | Yes | Category name, unique |
| type | VARCHAR(10) | Yes | income or expense |
| description | VARCHAR(200) | No | Category description |
| icon | VARCHAR(50) | No | Icon identifier |
| is_system | BOOLEAN | Yes | System category flag |
| is_active | BOOLEAN | Yes | Active status |
| created_at | DATETIME | Yes | Creation timestamp |

Business Rules:
- System categories (is_system=true) cannot be deleted
- Type cannot be changed after creation
- Deactivated categories not shown in dropdowns

---

## Entity: transactions

Core transaction records.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | INTEGER | Yes | Primary key |
| transaction_date | DATE | Yes | Date of transaction |
| amount | DECIMAL(12,2) | Yes | Transaction amount |
| type | VARCHAR(10) | Yes | income or expense |
| category_id | INTEGER | Yes | Foreign key to categories |
| description | VARCHAR(500) | No | Transaction description |
| vendor_id | INTEGER | No | Foreign key to vendors |
| payment_method | VARCHAR(30) | No | Payment method used |
| currency | VARCHAR(3) | Yes | Currency code, default TRY |
| exchange_rate | DECIMAL(10,4) | Yes | FX rate, default 1.0 |
| amount_try | DECIMAL(12,2) | Yes | Calculated TRY amount |
| receipt_path | VARCHAR(255) | No | Path to receipt file |
| notes | TEXT | No | Additional notes |
| user_id | INTEGER | No | User who created |
| created_at | DATETIME | Yes | Creation timestamp |
| updated_at | DATETIME | Yes | Last update timestamp |

Business Rules:
- amount must be positive
- transaction_date cannot be future
- amount_try = amount * exchange_rate
- category_id must reference existing category

---

## Entity: budgets

Monthly budget allocations by category.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | INTEGER | Yes | Primary key |
| category_id | INTEGER | Yes | Foreign key to categories |
| month | DATE | Yes | First day of budget month |
| amount | DECIMAL(12,2) | Yes | Budget amount in TRY |
| notes | VARCHAR(200) | No | Budget notes |
| created_at | DATETIME | Yes | Creation timestamp |
| updated_at | DATETIME | Yes | Last update timestamp |

Business Rules:
- One budget per category per month (unique constraint)
- amount must be >= 0
- Only expense categories can have budgets

---

## Entity: vendors

Suppliers and payees.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | INTEGER | Yes | Primary key |
| name | VARCHAR(100) | Yes | Vendor name, unique |
| contact_name | VARCHAR(100) | No | Contact person |
| email | VARCHAR(100) | No | Contact email |
| phone | VARCHAR(20) | No | Contact phone |
| address | VARCHAR(255) | No | Vendor address |
| tax_id | VARCHAR(20) | No | Tax identification |
| category_id | INTEGER | No | Default category |
| notes | TEXT | No | Additional notes |
| is_active | BOOLEAN | Yes | Active status |
| created_at | DATETIME | Yes | Creation timestamp |

---

## Entity: tags

Labels for transaction classification.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | INTEGER | Yes | Primary key |
| name | VARCHAR(30) | Yes | Tag name, unique |
| color | VARCHAR(7) | No | Hex color code |
| created_at | DATETIME | Yes | Creation timestamp |

---

## Entity: transaction_tags

Many-to-many relationship between transactions and tags.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| transaction_id | INTEGER | Yes | Foreign key to transactions |
| tag_id | INTEGER | Yes | Foreign key to tags |
| created_at | DATETIME | Yes | Creation timestamp |

Constraints:
- Primary key on (transaction_id, tag_id)
- Cascade delete from both parent tables

---

## Entity: alerts

System-generated notifications.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | INTEGER | Yes | Primary key |
| type | VARCHAR(30) | Yes | Alert type |
| severity | VARCHAR(10) | Yes | info, warning, or critical |
| message | VARCHAR(500) | Yes | Alert message |
| category_id | INTEGER | No | Related category |
| is_read | BOOLEAN | Yes | Read status |
| is_dismissed | BOOLEAN | Yes | Dismissed status |
| created_at | DATETIME | Yes | Creation timestamp |

---

## Value Lists

### Payment Methods

| Value | Description |
|-------|-------------|
| Cash | Cash payment |
| Credit Card | Credit card payment |
| Debit Card | Bank card payment |
| Bank Transfer | Wire transfer / EFT |
| Check | Paper check |
| Auto Payment | Automatic debit |

### Currencies

| Code | Name |
|------|------|
| TRY | Turkish Lira |
| USD | US Dollar |
| EUR | Euro |
| GBP | British Pound |

### User Roles

| Role | Description |
|------|-------------|
| owner | Full access |
| accountant | Financial operations |
| ops_manager | Budget management |
| employee | Basic transaction entry |

---

## Indexes

| Table | Index Name | Columns | Purpose |
|-------|------------|---------|---------|
| transactions | idx_transactions_date | transaction_date | Date filtering |
| transactions | idx_transactions_category | category_id | Category filtering |
| transactions | idx_transactions_type | type | Type filtering |
| budgets | idx_budgets_category_month | category_id, month | Lookup performance |
| alerts | idx_alerts_unread | is_read, created_at | Unread alert queries |
