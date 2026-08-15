from abc import ABC, abstractmethod
from typing import TypeVar

from sqlalchemy import delete, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

T = TypeVar("T")


class IRepository(ABC):
    model: type[T]

    @abstractmethod
    async def add(self, data: dict):
        pass

    @abstractmethod
    async def get(self, id: int):
        pass

    @abstractmethod
    async def update(self, id: int, data: dict):
        pass

    @abstractmethod
    async def delete(self, id: int):
        pass


class Repository(IRepository):
    model: type[T] = None

    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, data: dict):
        stmt = insert(self.model).values(**data).returning(self.model)

        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get(self, id: int):
        stmt = select(self.model).where(self.model.id == id)

        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def update(self, id: int, data: dict):
        stmt = (
            update(self.model)
            .values(**data)
            .where(self.model.id == id)
            .returning(self.model)
        )

        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def delete(self, id: int):
        stmt = delete(self.model).where(self.model.id == id)

        await self.session.execute(stmt)
