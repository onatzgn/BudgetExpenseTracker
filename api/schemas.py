# pydantic schemas for api endpoints

from pydantic import BaseModel, Field
from datetime import date
from typing import Optional, List
from enum import Enum


class TransactionType(str, Enum):
    income = "income"
    expense = "expense"


class CategoryType(str, Enum):
    income = "income"
    expense = "expense"


# category schemas

class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    type: CategoryType
    description: Optional[str] = None
    icon: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class Category(CategoryBase):
    id: int
    is_system: bool = False
    is_active: bool = True

    class Config:
        from_attributes = True


# vendor schemas

class VendorBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    contact_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    category_id: Optional[int] = None


class VendorCreate(VendorBase):
    pass


class Vendor(VendorBase):
    id: int
    is_active: bool = True

    class Config:
        from_attributes = True


# transaction schemas

class TransactionBase(BaseModel):
    transaction_date: date
    amount: float = Field(..., gt=0)
    type: TransactionType
    category_id: int
    description: Optional[str] = None
    vendor_id: Optional[int] = None
    payment_method: Optional[str] = None
    currency: str = "TRY"
    exchange_rate: float = 1.0
    notes: Optional[str] = None


class TransactionCreate(TransactionBase):
    pass


class TransactionUpdate(BaseModel):
    transaction_date: Optional[date] = None
    amount: Optional[float] = None
    type: Optional[TransactionType] = None
    category_id: Optional[int] = None
    description: Optional[str] = None
    vendor_id: Optional[int] = None
    payment_method: Optional[str] = None
    currency: Optional[str] = None
    exchange_rate: Optional[float] = None
    notes: Optional[str] = None


class Transaction(TransactionBase):
    id: int
    amount_try: float
    category_name: Optional[str] = None
    vendor_name: Optional[str] = None
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True


# budget schemas

class BudgetBase(BaseModel):
    category_id: int
    month: str = Field(..., pattern=r"^\d{4}-\d{2}$")
    amount: float = Field(..., ge=0)
    notes: Optional[str] = None


class BudgetCreate(BudgetBase):
    pass


class Budget(BudgetBase):
    id: int
    category_name: Optional[str] = None

    class Config:
        from_attributes = True


class BudgetVsActual(BaseModel):
    category_id: int
    category_name: str
    budget: float
    actual: float
    remaining: float
    pct_used: float
    status: str


# report schemas

class MonthlySummary(BaseModel):
    month: str
    total_income: float
    total_expense: float
    net_cashflow: float
    transaction_count: int


class CategoryBreakdown(BaseModel):
    category: str
    icon: Optional[str]
    amount: float
    count: int
    percentage: float


class Anomaly(BaseModel):
    category: str
    icon: Optional[str]
    current: float
    average: float
    deviation_pct: float
    severity: str
    label: str


# response models

class SuccessResponse(BaseModel):
    success: bool = True
    message: str


class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    detail: Optional[str] = None
