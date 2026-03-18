from application.base_interactor import Interactor
from application.dto.repository.product.query import UpdateProductQuery
from application.dto.repository.product_attribute.query import CreateProductAttributeQuery
from application.dto.repository.store_product.query import UpdateStoreProductQuery
from application.exceptions import ObjectNotFoundException
from application.interactors.products.update_product.dto import UpdateProductCommand
from application.interface.file_storage import IFileStorage
from application.interface.product_attribute_repository import IProductAttributeRepository
from application.interface.product_repository import IProductRepository
from application.interface.store_product_repository import IStoreProductRepository
from application.interface.uow import IUoW
from application.services.image_processor import ImageProcessor
from domain.entities.product import ProductEntity


class UpdateProductInteractor(Interactor):

    def __init__(
        self,
        product_repository: IProductRepository,
        store_product_repository: IStoreProductRepository,
        product_attribute_repository: IProductAttributeRepository,
        file_storage: IFileStorage,
        uow: IUoW,
    ) -> None:
        self._product_repo = product_repository
        self._store_product_repo = store_product_repository
        self._product_attribute_repo = product_attribute_repository
        self._file_storage = file_storage
        self._uow = uow

    async def __call__(self, cmd: UpdateProductCommand) -> ProductEntity:
        token = cmd.token_payload

        existing = await self._product_repo.get_by_id(cmd.product_id)
        if not existing or existing.org_id != token.org_id:
            raise ObjectNotFoundException(
                fields={"product_id": str(cmd.product_id)},
                message="Товар не найден",
            )

        # 1. Обработка изображения
        image_url: str | None = None
        if cmd.remove_image:
            if existing.image_url:
                await self._file_storage.delete(existing.image_url)
            await self._product_repo.clear_image(cmd.product_id)
        elif cmd.image:
            if existing.image_url:
                await self._file_storage.delete(existing.image_url)
            file_data, content_type = ImageProcessor.process(cmd.image)
            image_url = await self._file_storage.upload(
                file_data=file_data,
                filename="product.webp",
                content_type=content_type,
            )

        # 2. Обновление полей продукта
        product_query = UpdateProductQuery(
            name=cmd.name,
            sku=cmd.sku,
            barcode=cmd.barcode,
            sale_type=cmd.sale_type,
            image_url=image_url,
        )
        if any(v is not None for v in product_query.__dict__.values()):
            existing = await self._product_repo.update(cmd.product_id, product_query)

        # 3. Обновление цены и мин. порога
        store_query = UpdateStoreProductQuery(
            sell_price=cmd.sell_price,
            min_stock=cmd.min_stock_threshold,
        )
        if cmd.sell_price is not None or cmd.min_stock_threshold is not None:
            await self._store_product_repo.update_by_store_and_product(
                store_id=token.store_id,
                product_id=cmd.product_id,
                query=store_query,
            )

        # 4. Обновление атрибутов (полная перезапись)
        if cmd.attributes is not None:
            await self._product_attribute_repo.delete_by_product_id(cmd.product_id)
            if cmd.attributes:
                queries = [
                    CreateProductAttributeQuery(
                        product_id=cmd.product_id,
                        key=a.key,
                        value=a.value,
                    )
                    for a in cmd.attributes
                ]
                await self._product_attribute_repo.create_many(queries)

        await self._uow.commit()
        return existing
