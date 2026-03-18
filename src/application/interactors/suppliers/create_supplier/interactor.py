from application.base_interactor import Interactor
from application.dto.repository.supplier.query import CreateSupplierQuery
from application.interactors.suppliers.create_supplier.dto import CreateSupplierCommand
from application.interface.supplier_repository import ISupplierRepository
from application.interface.uow import IUoW
from domain.entities.supplier import SupplierEntity


class CreateSupplierInteractor(Interactor):

    def __init__(
        self,
        supplier_repository: ISupplierRepository,
        uow: IUoW,
    ) -> None:
        self._supplier_repo = supplier_repository
        self._uow = uow

    async def __call__(self, cmd: CreateSupplierCommand) -> SupplierEntity:
        supplier = await self._supplier_repo.create(
            CreateSupplierQuery(
                org_id=cmd.token_payload.org_id,
                name=cmd.name,
                phone=cmd.phone,
                email=cmd.email,
                company=cmd.company,
                notes=cmd.notes,
            )
        )
        await self._uow.commit()
        return supplier
