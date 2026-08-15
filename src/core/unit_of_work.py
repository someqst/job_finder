from abc import ABC, abstractmethod

from database.session import LocalSession


class IUnitOfWork(ABC):
    @abstractmethod
    async def __init__(self):
        pass

    @abstractmethod
    async def __aenter__(self):
        pass

    @abstractmethod
    async def __aexit__(self, exc_type, exc, tb):
        pass

    @abstractmethod
    async def rollback(self):
        pass

    @abstractmethod
    async def commit(self):
        pass


class UnitOfWork(IUnitOfWork):
    def __init__(self):
        self.session_factory = LocalSession
        self.session = self.session_factory()
