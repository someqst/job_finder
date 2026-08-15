from core.base_repository import Repository
from modules.user.model import User


class UserRepository(Repository):
    model = User
