from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field

from domain.enums import RefundMethod


class ReturnProductRequest(BaseModel):
    sale_product_id: UUID
    product_id: UUID
    quantity: Decimal = Field(gt=0)
    unit_price: Decimal = Field(gt=0)


class CreateReturnRequest(BaseModel):
    sale_id: UUID
    refund_method: RefundMethod
    products: list[ReturnProductRequest]
    store_id: UUID | None = None
    stock_id: UUID | None = None
    reason: str | None = None


class CreateReturnResponse(BaseModel):
    id: UUID
    org_id: UUID
    store_id: UUID
    sale_id: UUID
    employee_id: UUID
    reason: str | None
    refund_method: str | None
    total_amount: Decimal


class ReturnsListItemResponse(BaseModel):
    id: UUID
    sale_id: UUID
    employee_id: UUID
    refund_method: str
    total_amount: Decimal
    created_at: datetime


class ReturnsListGroupResponse(BaseModel):
    date: date
    returns: list[ReturnsListItemResponse]


class ReturnsListResponse(BaseModel):
    groups: list[ReturnsListGroupResponse]
    total: int


class ReturnDetailProductResponse(BaseModel):
    id: UUID
    sale_product_id: UUID
    product_id: UUID
    product_name: str
    quantity: Decimal
    unit_price: Decimal
    total_price: Decimal


class ReturnDetailResponse(BaseModel):
    id: UUID
    org_id: UUID
    store_id: UUID
    sale_id: UUID
    employee_id: UUID
    reason: str | None
    refund_method: str | None
    total_amount: Decimal
    created_at: datetime
    products: list[ReturnDetailProductResponse]
