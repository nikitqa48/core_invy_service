from application.base_interactor import Interactor
from application.interactors.suppliers.get_suppliers_list.dto import GetSuppliersListCommand
from application.interface.supplier_repository import ISupplierRepository
from domain.entities.supplier import SupplierEntity


class GetSuppliersListInteractor(Interactor):

    def __init__(self, supplier_repository: ISupplierRepository) -> None:
        self._supplier_repo = supplier_repository

    async def __call__(self, cmd: GetSuppliersListCommand) -> list[SupplierEntity]:
        return await self._supplier_repo.get_by_org_id(
            org_id=cmd.token_payload.org_id,
        )
