from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession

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

from infrastructure.database.postgres.repositories.inventory.converter import InventoryConverter
from infrastructure.database.postgres.repositories.inventory.repository import InventoryRepository
from infrastructure.database.postgres.repositories.inventory_product.converter import InventoryProductConverter
from infrastructure.database.postgres.repositories.inventory_product.repository import InventoryProductRepository
from infrastructure.database.postgres.repositories.product.converter import ProductConverter
from infrastructure.database.postgres.repositories.product.repository import ProductRepository
from infrastructure.database.postgres.repositories.product_attribute.converter import ProductAttributeConverter
from infrastructure.database.postgres.repositories.product_attribute.repository import ProductAttributeRepository
from infrastructure.database.postgres.repositories.receipt.converter import ReceiptConverter
from infrastructure.database.postgres.repositories.receipt.repository import ReceiptRepository
from infrastructure.database.postgres.repositories.receipt_product.converter import ReceiptProductConverter
from infrastructure.database.postgres.repositories.receipt_product.repository import ReceiptProductRepository
from infrastructure.database.postgres.repositories.return_product.converter import ReturnProductConverter
from infrastructure.database.postgres.repositories.return_product.repository import ReturnProductRepository
from infrastructure.database.postgres.repositories.sale.converter import SaleConverter
from infrastructure.database.postgres.repositories.sale.repository import SaleRepository
from infrastructure.database.postgres.repositories.sale_product.converter import SaleProductConverter
from infrastructure.database.postgres.repositories.sale_product.repository import SaleProductRepository
from infrastructure.database.postgres.repositories.sale_return.converter import SaleReturnConverter
from infrastructure.database.postgres.repositories.sale_return.repository import SaleReturnRepository
from infrastructure.database.postgres.repositories.stock.converter import StockConverter
from infrastructure.database.postgres.repositories.stock.repository import StockRepository
from infrastructure.database.postgres.repositories.stock_balance.converter import StockBalanceConverter
from infrastructure.database.postgres.repositories.stock_balance.repository import StockBalanceRepository
from infrastructure.database.postgres.repositories.stock_movement.converter import StockMovementConverter
from infrastructure.database.postgres.repositories.stock_movement.repository import StockMovementRepository
from infrastructure.database.postgres.repositories.store_product.converter import StoreProductConverter
from infrastructure.database.postgres.repositories.store_product.repository import StoreProductRepository
from infrastructure.database.postgres.repositories.supplier.converter import SupplierConverter
from infrastructure.database.postgres.repositories.supplier.repository import SupplierRepository


class RepositoryProvider(Provider):
    scope = Scope.REQUEST

    # --- Converters ---

    @provide(provides=ProductConverter)
    def provide_product_converter(self) -> ProductConverter:
        return ProductConverter()

    @provide(provides=StoreProductConverter)
    def provide_store_product_converter(self) -> StoreProductConverter:
        return StoreProductConverter()

    @provide(provides=StockBalanceConverter)
    def provide_stock_balance_converter(self) -> StockBalanceConverter:
        return StockBalanceConverter()

    @provide(provides=StockConverter)
    def provide_stock_converter(self) -> StockConverter:
        return StockConverter()

    @provide(provides=ProductAttributeConverter)
    def provide_product_attribute_converter(self) -> ProductAttributeConverter:
        return ProductAttributeConverter()

    @provide(provides=InventoryConverter)
    def provide_inventory_converter(self) -> InventoryConverter:
        return InventoryConverter()

    @provide(provides=InventoryProductConverter)
    def provide_inventory_product_converter(self) -> InventoryProductConverter:
        return InventoryProductConverter()

    @provide(provides=StockMovementConverter)
    def provide_stock_movement_converter(self) -> StockMovementConverter:
        return StockMovementConverter()

    @provide(provides=SaleConverter)
    def provide_sale_converter(self) -> SaleConverter:
        return SaleConverter()

    @provide(provides=SaleProductConverter)
    def provide_sale_product_converter(self) -> SaleProductConverter:
        return SaleProductConverter()

    @provide(provides=ReceiptConverter)
    def provide_receipt_converter(self) -> ReceiptConverter:
        return ReceiptConverter()

    @provide(provides=ReceiptProductConverter)
    def provide_receipt_product_converter(self) -> ReceiptProductConverter:
        return ReceiptProductConverter()

    @provide(provides=SaleReturnConverter)
    def provide_sale_return_converter(self) -> SaleReturnConverter:
        return SaleReturnConverter()

    @provide(provides=ReturnProductConverter)
    def provide_return_product_converter(self) -> ReturnProductConverter:
        return ReturnProductConverter()

    @provide(provides=SupplierConverter)
    def provide_supplier_converter(self) -> SupplierConverter:
        return SupplierConverter()

    # --- Repositories ---

    @provide(provides=IProductRepository)
    def provide_product_repository(
        self, session: AsyncSession, converter: ProductConverter,
    ) -> ProductRepository:
        return ProductRepository(session=session, converter=converter)

    @provide(provides=IStoreProductRepository)
    def provide_store_product_repository(
        self, session: AsyncSession, converter: StoreProductConverter,
    ) -> StoreProductRepository:
        return StoreProductRepository(session=session, converter=converter)

    @provide(provides=IStockBalanceRepository)
    def provide_stock_balance_repository(
        self, session: AsyncSession, converter: StockBalanceConverter,
    ) -> StockBalanceRepository:
        return StockBalanceRepository(session=session, converter=converter)

    @provide(provides=IStockRepository)
    def provide_stock_repository(
        self, session: AsyncSession, converter: StockConverter,
    ) -> StockRepository:
        return StockRepository(session=session, converter=converter)

    @provide(provides=IProductAttributeRepository)
    def provide_product_attribute_repository(
        self, session: AsyncSession, converter: ProductAttributeConverter,
    ) -> ProductAttributeRepository:
        return ProductAttributeRepository(session=session, converter=converter)

    @provide(provides=IInventoryRepository)
    def provide_inventory_repository(
        self, session: AsyncSession, converter: InventoryConverter,
    ) -> InventoryRepository:
        return InventoryRepository(session=session, converter=converter)

    @provide(provides=IInventoryProductRepository)
    def provide_inventory_product_repository(
        self, session: AsyncSession, converter: InventoryProductConverter,
    ) -> InventoryProductRepository:
        return InventoryProductRepository(session=session, converter=converter)

    @provide(provides=IStockMovementRepository)
    def provide_stock_movement_repository(
        self, session: AsyncSession, converter: StockMovementConverter,
    ) -> StockMovementRepository:
        return StockMovementRepository(session=session, converter=converter)

    @provide(provides=ISaleRepository)
    def provide_sale_repository(
        self, session: AsyncSession, converter: SaleConverter,
    ) -> SaleRepository:
        return SaleRepository(session=session, converter=converter)

    @provide(provides=ISaleProductRepository)
    def provide_sale_product_repository(
        self, session: AsyncSession, converter: SaleProductConverter,
    ) -> SaleProductRepository:
        return SaleProductRepository(session=session, converter=converter)

    @provide(provides=IReceiptRepository)
    def provide_receipt_repository(
        self, session: AsyncSession, converter: ReceiptConverter,
    ) -> ReceiptRepository:
        return ReceiptRepository(session=session, converter=converter)

    @provide(provides=IReceiptProductRepository)
    def provide_receipt_product_repository(
        self, session: AsyncSession, converter: ReceiptProductConverter,
    ) -> ReceiptProductRepository:
        return ReceiptProductRepository(session=session, converter=converter)

    @provide(provides=ISaleReturnRepository)
    def provide_sale_return_repository(
        self, session: AsyncSession, converter: SaleReturnConverter,
    ) -> SaleReturnRepository:
        return SaleReturnRepository(session=session, converter=converter)

    @provide(provides=IReturnProductRepository)
    def provide_return_product_repository(
        self, session: AsyncSession, converter: ReturnProductConverter,
    ) -> ReturnProductRepository:
        return ReturnProductRepository(session=session, converter=converter)

    @provide(provides=ISupplierRepository)
    def provide_supplier_repository(
        self, session: AsyncSession, converter: SupplierConverter,
    ) -> SupplierRepository:
        return SupplierRepository(session=session, converter=converter)
