from dataclasses import asdict

from application.dto.repository.supplier.query import CreateSupplierQuery
from application.interface.supplier_repository import ISupplierRepository
from domain.entities.supplier import SupplierEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.supplier import Supplier
from infrastructure.database.postgres.repositories.base import BaseRepository


class SupplierRepository(BaseRepository[Supplier, SupplierEntity], ISupplierRepository):

    model = Supplier

    @exception_mapper
    async def create(self, query: CreateSupplierQuery) -> SupplierEntity:
        model = Supplier(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        return self.converter.to_domain(model)
