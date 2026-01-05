# Process Flows

This document contains process flow diagrams using Mermaid syntax.

---

## 1. As-Is Process: Manual Expense Tracking

Current state process for expense tracking.

```mermaid
flowchart TD
    A[Employee makes purchase] --> B[Keeps paper receipt]
    B --> C{Remembers to record?}
    C -->|Yes| D[Enters in personal Excel]
    C -->|No| E[Receipt lost or forgotten]
    D --> F[Emails file at month end]
    E --> F
    F --> G[Accountant receives multiple files]
    G --> H[Manual consolidation]
    H --> I[Creates report]
    I --> J[Owner reviews 2-3 weeks later]
```

Issues:
- Multiple manual handoffs
- Data loss at step C
- Delayed reporting

---

## 2. To-Be Process: System-Enabled Tracking

Future state with proposed system.

```mermaid
flowchart TD
    A[Employee makes purchase] --> B[Logs into system]
    B --> C[Enters transaction]
    C --> D[System validates data]
    D --> E[Transaction saved]
    E --> F[Dashboard updates]
    F --> G{Budget threshold check}
    G -->|Under 80%| H[No action]
    G -->|Over 80%| I[Alert generated]
    H --> J[Owner views real-time]
    I --> J
```

Improvements:
- Single point of entry
- Immediate updates
- Proactive alerts

---

## 3. Transaction Entry Flow

```mermaid
flowchart TD
    A[User opens Transactions] --> B[Clicks Add Transaction]
    B --> C[Select Type]
    C --> D[Enter Amount]
    D --> E[Select Category]
    E --> F[Enter Date]
    F --> G[Optional: Add description]
    G --> H[Click Save]
    H --> I{Validation}
    I -->|Pass| J[Save to database]
    I -->|Fail| K[Show error message]
    K --> D
    J --> L[Show success message]
    L --> M[Return to list]
```

---

## 4. Budget Setup Flow

```mermaid
flowchart TD
    A[User opens Budgets] --> B[Select Set Budget tab]
    B --> C[Select Category]
    C --> D[Select Month]
    D --> E[Enter Amount]
    E --> F[Click Save]
    F --> G{Budget exists?}
    G -->|No| H[Create new budget]
    G -->|Yes| I[Update existing]
    H --> J[Confirmation]
    I --> J
    J --> K[Refresh budget list]
```

---

## 5. CSV Import Flow

```mermaid
flowchart TD
    A[User opens Import tab] --> B[Selects CSV file]
    B --> C[Upload file]
    C --> D[System reads file]
    D --> E{Valid format?}
    E -->|No| F[Show format error]
    E -->|Yes| G[Parse rows]
    G --> H[Validate each row]
    H --> I{All valid?}
    I -->|Yes| J[Import all records]
    I -->|No| K[Show validation errors]
    K --> L[Import valid rows only]
    J --> M[Show summary]
    L --> M
    M --> N[Refresh transaction list]
```

---

## 6. Report Generation Flow

```mermaid
flowchart TD
    A[User opens Reports] --> B[Select report type]
    B --> C[Select date range]
    C --> D[Apply filters]
    D --> E[Query database]
    E --> F[Generate charts]
    F --> G[Display results]
    G --> H{Export?}
    H -->|Yes| I[Generate CSV]
    I --> J[Download file]
    H -->|No| K[End]
    J --> K
```

---

## 7. Alert Generation Flow

```mermaid
flowchart TD
    A[Transaction saved] --> B[Calculate category total]
    B --> C[Get budget for category/month]
    C --> D{Budget exists?}
    D -->|No| E[No alert]
    D -->|Yes| F[Calculate percentage]
    F --> G{Percentage >= 100?}
    G -->|Yes| H[Create critical alert]
    G -->|No| I{Percentage >= 80?}
    I -->|Yes| J[Create warning alert]
    I -->|No| E
    H --> K[Display on dashboard]
    J --> K
```

---

## 8. Month-End Close Flow

```mermaid
flowchart TD
    A[Month ends] --> B[Review uncategorized transactions]
    B --> C[Assign categories]
    C --> D[Review budget vs actual]
    D --> E[Generate monthly report]
    E --> F[Export for records]
    F --> G[Copy budgets to next month]
    G --> H[Archive completed]
```

---

## Diagram Legend

| Symbol | Meaning |
|--------|---------|
| Rectangle | Process step |
| Diamond | Decision point |
| Arrow | Flow direction |
| Parallelogram | Input/Output |
