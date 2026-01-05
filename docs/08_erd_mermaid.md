# Entity Relationship Diagram

Database schema visualization using Mermaid syntax.

---

## ER Diagram

```mermaid
erDiagram
    users ||--o{ transactions : creates
    categories ||--o{ transactions : categorizes
    categories ||--o{ budgets : has
    vendors ||--o{ transactions : supplies
    transactions ||--o{ transaction_tags : has
    tags ||--o{ transaction_tags : applied_to
    categories ||--o{ alerts : triggers

    users {
        int id PK
        varchar username UK
        varchar email UK
        varchar password_hash
        varchar full_name
        varchar role
        boolean is_active
        datetime created_at
        datetime updated_at
    }

    categories {
        int id PK
        varchar name UK
        varchar type
        varchar description
        varchar icon
        boolean is_system
        boolean is_active
        datetime created_at
    }

    transactions {
        int id PK
        date transaction_date
        decimal amount
        varchar type
        int category_id FK
        varchar description
        int vendor_id FK
        varchar payment_method
        varchar currency
        decimal exchange_rate
        decimal amount_try
        varchar receipt_path
        text notes
        int user_id FK
        datetime created_at
        datetime updated_at
    }

    budgets {
        int id PK
        int category_id FK
        date month
        decimal amount
        varchar notes
        datetime created_at
        datetime updated_at
    }

    vendors {
        int id PK
        varchar name UK
        varchar contact_name
        varchar email
        varchar phone
        varchar address
        varchar tax_id
        int category_id FK
        text notes
        boolean is_active
        datetime created_at
    }

    tags {
        int id PK
        varchar name UK
        varchar color
        datetime created_at
    }

    transaction_tags {
        int transaction_id PK,FK
        int tag_id PK,FK
        datetime created_at
    }

    alerts {
        int id PK
        varchar type
        varchar severity
        varchar message
        int category_id FK
        boolean is_read
        boolean is_dismissed
        datetime created_at
    }
```

---

## Relationship Summary

| Relationship | Cardinality | Description |
|--------------|-------------|-------------|
| users to transactions | 1:N | User creates many transactions |
| categories to transactions | 1:N | Category has many transactions |
| categories to budgets | 1:N | Category has many budgets (one per month) |
| vendors to transactions | 1:N | Vendor has many transactions |
| transactions to transaction_tags | 1:N | Transaction has many tags |
| tags to transaction_tags | 1:N | Tag applied to many transactions |
| categories to alerts | 1:N | Category generates alerts |

---

## Key Constraints

| Constraint | Table | Description |
|------------|-------|-------------|
| PK | All tables | Auto-increment integer primary key |
| UK | users.username | Unique usernames |
| UK | users.email | Unique emails |
| UK | categories.name | Unique category names |
| UK | vendors.name | Unique vendor names |
| UK | tags.name | Unique tag names |
| UK | budgets(category_id, month) | One budget per category per month |
| FK | transactions.category_id | References categories |
| FK | transactions.vendor_id | References vendors (nullable) |
| FK | transactions.user_id | References users |
| FK | budgets.category_id | References categories |
| FK | transaction_tags.transaction_id | References transactions |
| FK | transaction_tags.tag_id | References tags |

---

## Notation

| Symbol | Meaning |
|--------|---------|
| PK | Primary Key |
| FK | Foreign Key |
| UK | Unique Key |
| ||--o{ | One to Many |
