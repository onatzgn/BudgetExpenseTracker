# fastapi rest api for budget tracker
# optional api layer - streamlit works without this

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from datetime import date
import sys
from pathlib import Path

# add parent dir to path
API_DIR = Path(__file__).parent
PROJECT_DIR = API_DIR.parent
sys.path.insert(0, str(PROJECT_DIR))

from app import db, analytics
from api.schemas import (
    Transaction, TransactionCreate, TransactionUpdate,
    Category, CategoryCreate,
    Budget, BudgetCreate, BudgetVsActual,
    Vendor, VendorCreate,
    MonthlySummary, CategoryBreakdown, Anomaly,
    SuccessResponse, ErrorResponse
)

# create app
app = FastAPI(
    title="SmallBiz Budget Tracker API",
    description="REST API for expense tracking and budgeting",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# cors
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# health check

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "service": "budget-tracker-api", "version": "1.0.0"}


@app.get("/health", tags=["Health"])
def health_check():
    try:
        tx_count = db.get_table_count("transactions")
        return {"status": "healthy", "database": "connected", "transaction_count": tx_count}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"database error: {str(e)}")


# transactions

@app.get("/transactions", response_model=List[Transaction], tags=["Transactions"])
def get_transactions(
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    category_id: Optional[int] = Query(None),
    tx_type: Optional[str] = Query(None),
    limit: int = Query(100, ge=1, le=1000)
):
    # returns transactions with filters
    transactions = db.get_all_transactions(
        start_date=start_date,
        end_date=end_date,
        category_id=category_id,
        tx_type=tx_type,
        limit=limit
    )
    return transactions


@app.post("/transactions", response_model=SuccessResponse, tags=["Transactions"])
def create_transaction(transaction: TransactionCreate):
    # creates new transaction
    try:
        tx_id = db.add_transaction(
            transaction_date=str(transaction.transaction_date),
            amount=transaction.amount,
            tx_type=transaction.type.value,
            category_id=transaction.category_id,
            description=transaction.description,
            vendor_id=transaction.vendor_id,
            payment_method=transaction.payment_method,
            currency=transaction.currency,
            exchange_rate=transaction.exchange_rate,
            notes=transaction.notes
        )
        return {"success": True, "message": f"transaction {tx_id} created"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.put("/transactions/{tx_id}", response_model=SuccessResponse, tags=["Transactions"])
def update_transaction(tx_id: int, transaction: TransactionUpdate):
    # updates transaction
    updates = transaction.model_dump(exclude_unset=True)
    if 'type' in updates:
        updates['type'] = updates['type'].value
    if 'transaction_date' in updates:
        updates['transaction_date'] = str(updates['transaction_date'])
    
    success = db.update_transaction(tx_id, **updates)
    if success:
        return {"success": True, "message": f"transaction {tx_id} updated"}
    raise HTTPException(status_code=404, detail="not found")


@app.delete("/transactions/{tx_id}", response_model=SuccessResponse, tags=["Transactions"])
def delete_transaction(tx_id: int):
    # deletes transaction
    success = db.delete_transaction(tx_id)
    if success:
        return {"success": True, "message": f"transaction {tx_id} deleted"}
    raise HTTPException(status_code=404, detail="not found")


# categories

@app.get("/categories", response_model=List[Category], tags=["Categories"])
def get_categories(cat_type: Optional[str] = Query(None)):
    if cat_type:
        return db.get_categories_by_type(cat_type)
    return db.get_all_categories()


@app.post("/categories", response_model=SuccessResponse, tags=["Categories"])
def create_category(category: CategoryCreate):
    try:
        cat_id = db.add_category(
            name=category.name,
            cat_type=category.type.value,
            description=category.description
        )
        return {"success": True, "message": f"category {cat_id} created"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# budgets

@app.get("/budgets", response_model=List[Budget], tags=["Budgets"])
def get_budgets(month: Optional[str] = Query(None)):
    return db.get_all_budgets(month)


@app.post("/budgets", response_model=SuccessResponse, tags=["Budgets"])
def create_budget(budget: BudgetCreate):
    try:
        budget_id = db.set_budget(
            category_id=budget.category_id,
            month=budget.month,
            amount=budget.amount,
            notes=budget.notes
        )
        return {"success": True, "message": f"budget {budget_id} saved"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/budgets/vs-actual", response_model=List[BudgetVsActual], tags=["Budgets"])
def get_budget_vs_actual(month: str = Query(...)):
    results = analytics.budget_vs_actual(month)
    for r in results:
        if r['pct_used'] >= 100:
            r['status'] = 'over'
        elif r['pct_used'] >= 80:
            r['status'] = 'warning'
        else:
            r['status'] = 'ok'
    return results


# vendors

@app.get("/vendors", response_model=List[Vendor], tags=["Vendors"])
def get_vendors():
    return db.get_all_vendors()


@app.post("/vendors", response_model=SuccessResponse, tags=["Vendors"])
def create_vendor(vendor: VendorCreate):
    try:
        vendor_id = db.add_vendor(
            name=vendor.name,
            category_id=vendor.category_id,
            contact_name=vendor.contact_name
        )
        return {"success": True, "message": f"vendor {vendor_id} created"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# reports

@app.get("/reports/monthly-summary", response_model=MonthlySummary, tags=["Reports"])
def get_monthly_summary(month: Optional[str] = Query(None)):
    return analytics.monthly_summary(month)


@app.get("/reports/category-breakdown", response_model=List[CategoryBreakdown], tags=["Reports"])
def get_category_breakdown(month: Optional[str] = Query(None), tx_type: str = Query("expense")):
    return analytics.category_breakdown(month, tx_type)


@app.get("/reports/anomalies", response_model=List[Anomaly], tags=["Reports"])
def get_anomalies(threshold: float = Query(50.0)):
    return analytics.anomaly_detection(threshold)


@app.get("/reports/top-vendors", tags=["Reports"])
def get_top_vendors(month: Optional[str] = Query(None), limit: int = Query(10, ge=1, le=50)):
    return analytics.top_vendors(month, limit)


@app.get("/reports/forecast", tags=["Reports"])
def get_forecast(months: int = Query(1, ge=1, le=12)):
    return analytics.cashflow_forecast(months)


# data quality

@app.get("/data-quality", tags=["Data Quality"])
def get_data_quality():
    return analytics.data_quality_report()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
