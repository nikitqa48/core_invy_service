from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field

from domain.enums import PaymentMethod


class SaleProductRequest(BaseModel):
    product_id: UUID
    quantity: Decimal = Field(gt=0)
    unit_price: Decimal = Field(gt=0)
    discount_amount: Decimal = Field(default=0, ge=0)


class CreateSaleRequest(BaseModel):
    payment_method: PaymentMethod
    products: list[SaleProductRequest]
    store_id: UUID | None = None
    stock_id: UUID | None = None
    notes: str | None = None


class CreateSaleResponse(BaseModel):
    id: UUID
    org_id: UUID
    store_id: UUID
    employee_id: UUID
    payment_method: PaymentMethod | None
    total_amount: Decimal
    total_discount: Decimal | None
    total_cost: Decimal | None
    total_profit: Decimal | None
    status: str | None
    notes: str | None


class TodaySaleItemResponse(BaseModel):
    id: UUID
    employee_id: UUID
    employee_name: str
    payment_method: str
    total_amount: Decimal
    total_discount: Decimal
    status: str


class TodaySalesResponse(BaseModel):
    revenue: Decimal
    revenue_yesterday: Decimal
    revenue_change_percent: Decimal
    sales_count: int
    average_check: Decimal
    returns_amount: Decimal
    sales: list[TodaySaleItemResponse]


class SalesListItemResponse(BaseModel):
    id: UUID
    employee_id: UUID
    employee_name: str
    status: str
    payment_method: str
    total_amount: Decimal
    total_discount: Decimal
    created_at: datetime


class SalesListGroupResponse(BaseModel):
    date: date
    sales: list[SalesListItemResponse]


class SalesListResponse(BaseModel):
    groups: list[SalesListGroupResponse]
    total: int


class SalesReportSummaryResponse(BaseModel):
    revenue: Decimal
    profit: Decimal
    profit_calculated_for: int
    profit_total_products: int
    sales_count: int
    avg_check: Decimal


class SalesReportProductResponse(BaseModel):
    product_id: UUID
    product_name: str
    revenue: Decimal
    sold_count: Decimal
    was_in_stock: int
    current_stock: int


class SalesReportResponse(BaseModel):
    summary: SalesReportSummaryResponse
    products: list[SalesReportProductResponse]


class SaleDetailProductResponse(BaseModel):
    id: UUID
    product_id: UUID
    product_name: str
    sale_type: str | None
    quantity: Decimal
    unit_price: Decimal
    discount_amount: Decimal | None
    total_price: Decimal


class SaleDetailResponse(BaseModel):
    id: UUID
    org_id: UUID
    store_id: UUID
    employee_id: UUID
    employee_name: str | None
    payment_method: str | None
    total_amount: Decimal
    total_discount: Decimal | None
    total_cost: Decimal | None
    total_profit: Decimal | None
    status: str | None
    notes: str | None
    created_at: datetime
    products: list[SaleDetailProductResponse]
