from application.base_interactor import Interactor
from application.interactors.sales.get_sales_report.dto import (
    GetSalesReportCommand,
    SalesReportResultDTO,
)
from application.interface.sale_repository import ISaleRepository


class GetSalesReportInteractor(Interactor):

    def __init__(
        self,
        sale_repository: ISaleRepository,
    ) -> None:
        self._sale_repo = sale_repository

    async def __call__(self, cmd: GetSalesReportCommand) -> SalesReportResultDTO:
        token = cmd.token_payload
        return await self._sale_repo.get_sales_report(
            org_id=token.org_id,
            store_id=token.store_id,
            date_from=cmd.date_from,
            date_to=cmd.date_to,
        )
