from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field


class InventoryItemRequest(BaseModel):
    product_id: UUID
    product_name: str
    actual_quantity: int = Field(ge=0)


class CreateInventoryRequest(BaseModel):
    stock_id: UUID | None = None
    inventory_date: date
    notes: str | None = None
    items: list[InventoryItemRequest]


class InventoriesListItemResponse(BaseModel):
    id: UUID
    stock_id: UUID
    employee_id: UUID
    inventory_date: date
    status: str
    total_checked: int
    total_matched: int
    total_discrepancy: int
    shortage_amount: Decimal
    surplus_amount: Decimal
    created_at: datetime


class InventoriesListGroupResponse(BaseModel):
    date: date
    inventories: list[InventoriesListItemResponse]


class InventoriesListResponse(BaseModel):
    groups: list[InventoriesListGroupResponse]
    total: int


class InventoryDetailProductResponse(BaseModel):
    id: UUID
    product_id: UUID
    product_name: str
    expected_quantity: int
    actual_quantity: int
    difference: int


class InventoryDetailResponse(BaseModel):
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    employee_id: UUID
    inventory_date: date
    notes: str | None
    status: str | None
    total_checked: int | None
    total_matched: int | None
    total_discrepancy: int | None
    shortage_amount: Decimal | None
    surplus_amount: Decimal | None
    created_at: datetime
    products: list[InventoryDetailProductResponse]
