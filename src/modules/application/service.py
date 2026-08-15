from core.unit_of_work import IUnitOfWork


class ApplicationService:
    def __init__(self, uow: IUnitOfWork):
        self.uow = uow
