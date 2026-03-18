from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field


class ReceiptProductRequest(BaseModel):
    product_id: UUID
    quantity: int
    purchase_price: Decimal


class CreateReceiptRequest(BaseModel):
    supplier_id: UUID
    products: list[ReceiptProductRequest]
    store_id: UUID | None = None
    stock_id: UUID | None = None
    receipt_date: date | None = None
    invoice_number: str | None = None
    notes: str | None = None


class CreateReceiptResponse(BaseModel):
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    supplier_id: UUID
    employee_id: UUID
    employee_name: str | None
    receipt_date: date
    total_products: int | None
    total_amount: Decimal | None
    status: str | None
    invoice_number: str | None
    notes: str | None


class ReceiptsListItemResponse(BaseModel):
    id: UUID
    supplier_id: UUID
    employee_id: UUID
    employee_name: str
    status: str
    total_products: int
    total_amount: Decimal
    receipt_date: date
    created_at: datetime


class ReceiptsListGroupResponse(BaseModel):
    date: date
    receipts: list[ReceiptsListItemResponse]


class ReceiptsListResponse(BaseModel):
    groups: list[ReceiptsListGroupResponse]
    total: int


class ReceiptDetailProductResponse(BaseModel):
    id: UUID
    product_id: UUID
    product_name: str
    quantity: int
    purchase_price: Decimal
    total_price: Decimal


class ReceiptDetailResponse(BaseModel):
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    supplier_id: UUID
    employee_id: UUID
    employee_name: str | None
    receipt_date: date
    invoice_number: str | None
    notes: str | None
    status: str | None
    total_products: int | None
    total_amount: Decimal | None
    created_at: datetime
    products: list[ReceiptDetailProductResponse]
