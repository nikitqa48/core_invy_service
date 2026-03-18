from application.base_interactor import Interactor
from application.dto.repository.product.query import CreateProductQuery
from application.dto.repository.product_attribute.query import CreateProductAttributeQuery
from application.dto.repository.stock_balance.query import CreateStockBalanceQuery
from application.dto.repository.stock_movement.query import CreateStockMovementQuery
from application.dto.repository.store_product.query import CreateStoreProductQuery
from application.exceptions import ObjectNotFoundException
from application.interactors.products.create_product.dto import CreateProductCommand
from application.interface.file_storage import IFileStorage
from application.interface.product_attribute_repository import IProductAttributeRepository
from application.interface.product_repository import IProductRepository
from application.interface.stock_balance_repository import IStockBalanceRepository
from application.interface.stock_movement_repository import IStockMovementRepository
from application.interface.stock_repository import IStockRepository
from application.interface.store_product_repository import IStoreProductRepository
from application.interface.uow import IUoW
from application.services.image_processor import ImageProcessor
from domain.entities.product import ProductEntity


class CreateProductInteractor(Interactor):

    def __init__(
        self,
        product_repository: IProductRepository,
        store_product_repository: IStoreProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_attribute_repository: IProductAttributeRepository,
        file_storage: IFileStorage,
        uow: IUoW,
    ) -> None:
        self._product_repo = product_repository
        self._store_product_repo = store_product_repository
        self._stock_balance_repo = stock_balance_repository
        self._stock_movement_repo = stock_movement_repository
        self._stock_repo = stock_repository
        self._product_attribute_repo = product_attribute_repository
        self._file_storage = file_storage
        self._uow = uow

    async def __call__(self, cmd: CreateProductCommand) -> ProductEntity:
        token = cmd.token_payload

        # 0. Загрузить изображение если передано
        image_url: str | None = None
        if cmd.image:
            file_data, content_type = ImageProcessor.process(cmd.image)
            image_url = await self._file_storage.upload(
                file_data=file_data,
                filename="product.webp",
                content_type=content_type,
            )

        # 1. Создать товар
        product = await self._product_repo.create(
            CreateProductQuery(
                org_id=token.org_id,
                name=cmd.name,
                sku=cmd.sku,
                barcode=cmd.barcode,
                sale_type=cmd.sale_type,
                image_url=image_url,
            )
        )

        # 2. Привязать цену к магазину
        await self._store_product_repo.create(
            CreateStoreProductQuery(
                store_id=token.store_id,
                product_id=product.id,
                sell_price=cmd.sell_price,
                min_stock=cmd.min_stock_threshold,
            )
        )

        # 3. Определить склад
        stock_id = cmd.stock_id
        if not stock_id:
            default_stock = await self._stock_repo.get_default_by_store_id(token.store_id)
            if not default_stock:
                raise ObjectNotFoundException(
                    fields={"store_id": str(token.store_id)},
                    message="Склад по умолчанию не найден",
                )
            stock_id = default_stock.id

        # 4. Начальный остаток
        await self._stock_balance_repo.create(
            CreateStockBalanceQuery(
                org_id=token.org_id,
                store_id=token.store_id,
                stock_id=stock_id,
                product_id=product.id,
                quantity=cmd.quantity,
            )
        )

        # 5. Движение начального остатка
        if cmd.quantity > 0:
            await self._stock_movement_repo.create(
                CreateStockMovementQuery(
                    org_id=token.org_id,
                    store_id=token.store_id,
                    stock_id=stock_id,
                    product_id=product.id,
                    type="INITIAL",
                    quantity=cmd.quantity,
                    reference_id=product.id,
                )
            )

        # 6. Атрибуты
        if cmd.attributes:
            queries = [
                CreateProductAttributeQuery(
                    product_id=product.id,
                    key=a.key,
                    value=a.value,
                )
                for a in cmd.attributes
            ]
            await self._product_attribute_repo.create_many(queries)

        # 7. Коммит
        await self._uow.commit()

        return product
