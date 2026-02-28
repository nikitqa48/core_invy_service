from application.common_query import PaginatingFields
from application.interactors.products.get_products_list.dto import GetProductsListCommand
from domain.entities.product import ProductEntity
from presentation.http.converters.base import BasePresentationConverter
from presentation.http.routers.v1.products.schemas import (
    GetProductsListRequest,
    GetProductsListResponse,
    ProductResponse,
)


class GetProductsListConverter(
    BasePresentationConverter[GetProductsListRequest, GetProductsListCommand, list[ProductEntity]],
):

    def to_command(self, dto: GetProductsListRequest) -> GetProductsListCommand:
        return GetProductsListCommand(
            pagination=PaginatingFields(
                limit=dto.limit,
                offset=dto.offset,
            ),
            search=dto.search,
        )

    def to_response(self, result: list[ProductEntity]) -> GetProductsListResponse:
        return GetProductsListResponse(
            products=[
                ProductResponse(
                    id=entity.id,
                    org_id=entity.org_id,
                    name=entity.name,
                    sku=entity.sku,
                    barcode=entity.barcode,
                    sale_type=entity.sale_type,
                    image_url=entity.image_url,
                    is_active=entity.is_active,
                    created_at=entity.created_at,
                    updated_at=entity.updated_at,
                )
                for entity in result
            ]
        )
