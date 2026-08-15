from pydantic import BaseModel


class VacancyModel(BaseModel):
    id: int
    title: str
    employer: str
    url: str
