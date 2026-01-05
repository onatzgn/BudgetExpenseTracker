# SmallBiz Budget and Expense Tracker

A budget and expense management system for small businesses.

![Tests](https://github.com/yourusername/smallbiz-budget-expense-tracker/workflows/Tests/badge.svg)

## Overview

This system helps small businesses (1-20 employees) manage their finances by providing:

- Centralized expense and income tracking
- Monthly budget management by category
- Financial reporting and analytics
- Spending anomaly detection

## Features

| Module | Description |
|--------|-------------|
| Documentation | BRD, FRD, user stories, process flows, ERD, KPIs, RTM, test plans |
| Dashboard | 4-page Streamlit application for data visualization |
| Database | SQLite with reporting queries |
| API | Optional FastAPI REST endpoints |

## Installation

Requirements:
- Python 3.11 or higher
- pip

Steps:

1. Clone the repository
```bash
git clone https://github.com/yourusername/smallbiz-budget-expense-tracker.git
cd smallbiz-budget-expense-tracker
```

2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Initialize database
```bash
python app/seed_db.py
```

5. Run application
```bash
streamlit run app/streamlit_app.py
```

6. Open http://localhost:8501 in browser

## Running Tests

```bash
pytest tests/ -v
```

With coverage report:
```bash
pytest tests/ --cov=app --cov-report=html
```

## Docker

```bash
docker-compose up --build
```

## API (Optional)

```bash
uvicorn api.main:app --reload --port 8000
```

API documentation available at http://localhost:8000/docs

## Project Structure

```
smallbiz-budget-expense-tracker/
├── docs/                   # Business analysis documentation
├── data/                   # Sample datasets
├── app/                    # Streamlit application
├── api/                    # FastAPI service
├── sql/                    # Database schema
├── scripts/                # Utility scripts
├── tests/                  # Unit tests
├── screenshots/            # Application screenshots
└── .github/workflows/      # CI/CD configuration
```

## Documentation

The docs folder contains:

- Problem overview and stakeholder analysis
- Business Requirements Document (BRD)
- Functional Requirements Document (FRD)
- User stories with acceptance criteria
- Process flow diagrams
- Data dictionary and ERD
- KPIs and success metrics
- Requirements traceability matrix
- Test plan and UAT scenarios
- SQL reporting examples

## SQL Examples

See `docs/13_sql_reporting_examples.md` for query examples including:

- Monthly expense by category
- Budget vs actual comparison
- Top vendors analysis
- Trend analysis
- Anomaly detection

## Tech Stack

- Python 3.11
- Streamlit (dashboard)
- SQLite (database)
- Pandas (data processing)
- Matplotlib (charts)
- FastAPI (optional REST API)
- Pytest (testing)

## Future Development

Phase 2:
- Multi-user support
- Role-based access control
- Session management

Phase 3:
- PostgreSQL migration
- Cloud deployment
- CI/CD pipeline

## License

MIT License
