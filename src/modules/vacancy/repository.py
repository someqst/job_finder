from core.base_repository import Repository
from modules.vacancy.model import Vacancy


class VacancyRepository(Repository):
    model = Vacancy
