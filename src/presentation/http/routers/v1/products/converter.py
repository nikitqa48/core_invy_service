from application.common_query import PaginatingFields
from application.interactors.products.get_products_list.dto import GetProductsListCommand, ProductListResultDTO
from presentation.http.converters.base import BasePresentationConverter
from presentation.http.routers.v1.products.schemas import (
    GetProductsListRequest,
    GetProductsListResponse,
    ProductResponse,
    CountsResponse,
)


class GetProductsListConverter(
    BasePresentationConverter[GetProductsListRequest, GetProductsListCommand, ProductListResultDTO],
):

    def to_command(self, dto: GetProductsListRequest) -> GetProductsListCommand:
        return GetProductsListCommand(
            pagination=PaginatingFields(
                limit=dto.limit,
                offset=dto.offset,
            ),
            search=dto.search,
        )

    def to_response(self, result: ProductListResultDTO) -> GetProductsListResponse:
        return GetProductsListResponse(
            items=[
                ProductResponse(
                    id=item.id,
                    name=item.name,
                    sku=item.sku,
                    barcode=item.barcode,
                    sell_price=item.sell_price,
                    sale_type=item.sale_type,
                    image_url=item.image_url,
                    min_stock_threshold=item.min_stock_threshold,
                    stock_quantity=item.stock_quantity,
                )
                for item in result.items
            ],
            total=result.total,
            counts=CountsResponse(
                all=result.counts.all,
                low=result.counts.low,
                out=result.counts.out,
            ),
        )
