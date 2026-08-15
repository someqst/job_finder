from core.base_repository import Repository
from modules.application.model import Application


class ApplicationRepository(Repository):
    model = Application
