from dishka import Provider, Scope, provide

from application.interactors.inventory.create_inventory.interactor import CreateInventoryInteractor
from application.interactors.inventory.get_inventories_list.interactor import GetInventoriesListInteractor
from application.interactors.inventory.get_inventory_detail.interactor import GetInventoryDetailInteractor
from application.interactors.products.create_product.interactor import CreateProductInteractor
from application.interactors.products.update_product.interactor import UpdateProductInteractor
from application.interactors.receipts.create_receipt.interactor import CreateReceiptInteractor
from application.interactors.receipts.get_receipt_detail.interactor import GetReceiptDetailInteractor
from application.interactors.receipts.get_receipts_list.interactor import GetReceiptsListInteractor
from application.interactors.products.get_product_detail.interactor import GetProductDetailInteractor
from application.interactors.products.get_products_list.interactor import GetProductListInteractor
from application.interactors.returns.create_return.interactor import CreateReturnInteractor
from application.interactors.returns.get_return_detail.interactor import GetReturnDetailInteractor
from application.interactors.returns.get_returns_list.interactor import GetReturnsListInteractor
from application.interactors.sales.create_sale.interactor import CreateSaleInteractor
from application.interactors.sales.get_sale_detail.interactor import GetSaleDetailInteractor
from application.interactors.sales.get_sales_list.interactor import GetSalesListInteractor
from application.interactors.sales.get_sales_report.interactor import GetSalesReportInteractor
from application.interactors.sales.get_today_sales.interactor import GetTodaySalesInteractor
from application.interactors.suppliers.create_supplier.interactor import CreateSupplierInteractor
from application.interactors.suppliers.get_suppliers_list.interactor import GetSuppliersListInteractor
from application.interface.file_storage import IFileStorage
from application.interface.inventory_product_repository import IInventoryProductRepository
from application.interface.inventory_repository import IInventoryRepository
from application.interface.product_attribute_repository import IProductAttributeRepository
from application.interface.product_repository import IProductRepository
from application.interface.receipt_product_repository import IReceiptProductRepository
from application.interface.receipt_repository import IReceiptRepository
from application.interface.return_product_repository import IReturnProductRepository
from application.interface.sale_product_repository import ISaleProductRepository
from application.interface.sale_repository import ISaleRepository
from application.interface.sale_return_repository import ISaleReturnRepository
from application.interface.stock_balance_repository import IStockBalanceRepository
from application.interface.stock_movement_repository import IStockMovementRepository
from application.interface.stock_repository import IStockRepository
from application.interface.store_product_repository import IStoreProductRepository
from application.interface.supplier_repository import ISupplierRepository
from application.interface.uow import IUoW


class InteractorProvider(Provider):
    scope = Scope.REQUEST

    @provide(scope=scope, provides=GetProductListInteractor)
    def get_products_list_interactor(
        self, product_repository: IProductRepository
    ) -> GetProductListInteractor:
        return GetProductListInteractor(
            product_repository=product_repository
        )

    @provide(scope=scope, provides=GetProductDetailInteractor)
    def get_product_detail_interactor(
        self, product_repository: IProductRepository
    ) -> GetProductDetailInteractor:
        return GetProductDetailInteractor(
            product_repository=product_repository
        )

    @provide(scope=scope, provides=CreateProductInteractor)
    def create_product_interactor(
        self,
        product_repository: IProductRepository,
        store_product_repository: IStoreProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_attribute_repository: IProductAttributeRepository,
        file_storage: IFileStorage,
        uow: IUoW,
    ) -> CreateProductInteractor:
        return CreateProductInteractor(
            product_repository=product_repository,
            store_product_repository=store_product_repository,
            stock_balance_repository=stock_balance_repository,
            stock_movement_repository=stock_movement_repository,
            stock_repository=stock_repository,
            product_attribute_repository=product_attribute_repository,
            file_storage=file_storage,
            uow=uow,
        )

    @provide(scope=scope, provides=UpdateProductInteractor)
    def update_product_interactor(
        self,
        product_repository: IProductRepository,
        store_product_repository: IStoreProductRepository,
        product_attribute_repository: IProductAttributeRepository,
        file_storage: IFileStorage,
        uow: IUoW,
    ) -> UpdateProductInteractor:
        return UpdateProductInteractor(
            product_repository=product_repository,
            store_product_repository=store_product_repository,
            product_attribute_repository=product_attribute_repository,
            file_storage=file_storage,
            uow=uow,
        )

    @provide(scope=scope, provides=GetInventoriesListInteractor)
    def get_inventories_list_interactor(
        self, inventory_repository: IInventoryRepository,
    ) -> GetInventoriesListInteractor:
        return GetInventoriesListInteractor(
            inventory_repository=inventory_repository,
        )

    @provide(scope=scope, provides=GetInventoryDetailInteractor)
    def get_inventory_detail_interactor(
        self,
        inventory_repository: IInventoryRepository,
        inventory_product_repository: IInventoryProductRepository,
    ) -> GetInventoryDetailInteractor:
        return GetInventoryDetailInteractor(
            inventory_repository=inventory_repository,
            inventory_product_repository=inventory_product_repository,
        )

    @provide(scope=scope, provides=CreateInventoryInteractor)
    def create_inventory_interactor(
        self,
        inventory_repository: IInventoryRepository,
        inventory_product_repository: IInventoryProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        uow: IUoW,
    ) -> CreateInventoryInteractor:
        return CreateInventoryInteractor(
            inventory_repository=inventory_repository,
            inventory_product_repository=inventory_product_repository,
            stock_balance_repository=stock_balance_repository,
            stock_movement_repository=stock_movement_repository,
            stock_repository=stock_repository,
            uow=uow,
        )

    @provide(scope=scope, provides=GetSaleDetailInteractor)
    def get_sale_detail_interactor(
        self,
        sale_repository: ISaleRepository,
        sale_product_repository: ISaleProductRepository,
    ) -> GetSaleDetailInteractor:
        return GetSaleDetailInteractor(
            sale_repository=sale_repository,
            sale_product_repository=sale_product_repository,
        )

    @provide(scope=scope, provides=GetSalesListInteractor)
    def get_sales_list_interactor(
        self, sale_repository: ISaleRepository,
    ) -> GetSalesListInteractor:
        return GetSalesListInteractor(
            sale_repository=sale_repository,
        )

    @provide(scope=scope, provides=GetTodaySalesInteractor)
    def get_today_sales_interactor(
        self, sale_repository: ISaleRepository,
    ) -> GetTodaySalesInteractor:
        return GetTodaySalesInteractor(
            sale_repository=sale_repository,
        )

    @provide(scope=scope, provides=GetSalesReportInteractor)
    def get_sales_report_interactor(
        self, sale_repository: ISaleRepository,
    ) -> GetSalesReportInteractor:
        return GetSalesReportInteractor(
            sale_repository=sale_repository,
        )

    @provide(scope=scope, provides=CreateSaleInteractor)
    def create_sale_interactor(
        self,
        sale_repository: ISaleRepository,
        sale_product_repository: ISaleProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_repository: IProductRepository,
        uow: IUoW,
    ) -> CreateSaleInteractor:
        return CreateSaleInteractor(
            sale_repository=sale_repository,
            sale_product_repository=sale_product_repository,
            stock_balance_repository=stock_balance_repository,
            stock_movement_repository=stock_movement_repository,
            stock_repository=stock_repository,
            product_repository=product_repository,
            uow=uow,
        )

    @provide(scope=scope, provides=GetReturnsListInteractor)
    def get_returns_list_interactor(
        self, sale_return_repository: ISaleReturnRepository,
    ) -> GetReturnsListInteractor:
        return GetReturnsListInteractor(
            sale_return_repository=sale_return_repository,
        )

    @provide(scope=scope, provides=GetReturnDetailInteractor)
    def get_return_detail_interactor(
        self,
        sale_return_repository: ISaleReturnRepository,
        return_product_repository: IReturnProductRepository,
    ) -> GetReturnDetailInteractor:
        return GetReturnDetailInteractor(
            sale_return_repository=sale_return_repository,
            return_product_repository=return_product_repository,
        )

    @provide(scope=scope, provides=CreateReturnInteractor)
    def create_return_interactor(
        self,
        sale_return_repository: ISaleReturnRepository,
        return_product_repository: IReturnProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_repository: IProductRepository,
        uow: IUoW,
    ) -> CreateReturnInteractor:
        return CreateReturnInteractor(
            sale_return_repository=sale_return_repository,
            return_product_repository=return_product_repository,
            stock_balance_repository=stock_balance_repository,
            stock_movement_repository=stock_movement_repository,
            stock_repository=stock_repository,
            product_repository=product_repository,
            uow=uow,
        )

    @provide(scope=scope, provides=GetReceiptDetailInteractor)
    def get_receipt_detail_interactor(
        self,
        receipt_repository: IReceiptRepository,
        receipt_product_repository: IReceiptProductRepository,
    ) -> GetReceiptDetailInteractor:
        return GetReceiptDetailInteractor(
            receipt_repository=receipt_repository,
            receipt_product_repository=receipt_product_repository,
        )

    @provide(scope=scope, provides=GetReceiptsListInteractor)
    def get_receipts_list_interactor(
        self, receipt_repository: IReceiptRepository,
    ) -> GetReceiptsListInteractor:
        return GetReceiptsListInteractor(
            receipt_repository=receipt_repository,
        )

    @provide(scope=scope, provides=CreateReceiptInteractor)
    def create_receipt_interactor(
        self,
        receipt_repository: IReceiptRepository,
        receipt_product_repository: IReceiptProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_repository: IProductRepository,
        uow: IUoW,
    ) -> CreateReceiptInteractor:
        return CreateReceiptInteractor(
            receipt_repository=receipt_repository,
            receipt_product_repository=receipt_product_repository,
            stock_balance_repository=stock_balance_repository,
            stock_movement_repository=stock_movement_repository,
            stock_repository=stock_repository,
            product_repository=product_repository,
            uow=uow,
        )

    @provide(scope=scope, provides=GetSuppliersListInteractor)
    def get_suppliers_list_interactor(
        self, supplier_repository: ISupplierRepository,
    ) -> GetSuppliersListInteractor:
        return GetSuppliersListInteractor(
            supplier_repository=supplier_repository,
        )

    @provide(scope=scope, provides=CreateSupplierInteractor)
    def create_supplier_interactor(
        self,
        supplier_repository: ISupplierRepository,
        uow: IUoW,
    ) -> CreateSupplierInteractor:
        return CreateSupplierInteractor(
            supplier_repository=supplier_repository,
            uow=uow,
        )
