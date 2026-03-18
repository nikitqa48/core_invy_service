from fastapi import APIRouter
from presentation.http.routers.v1.inventory.router import inventory_router
from presentation.http.routers.v1.products.router import products_router
from presentation.http.routers.v1.receipts.router import receipts_router
from presentation.http.routers.v1.returns.router import returns_router
from presentation.http.routers.v1.sales.router import sales_router
from presentation.http.routers.v1.suppliers.router import suppliers_router

api_router = APIRouter()

api_router.include_router(products_router, tags=["Products"])
api_router.include_router(inventory_router, tags=["Inventory"])
api_router.include_router(sales_router, tags=["Sales"])
api_router.include_router(returns_router, tags=["Returns"])
api_router.include_router(receipts_router, tags=["Receipts"])
api_router.include_router(suppliers_router, tags=["Suppliers"])
