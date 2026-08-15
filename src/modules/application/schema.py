from datetime import datetime

from pydantic import BaseModel


class Application(BaseModel):
    id: int
    user_id: int
    vacancy_id: int
    applied: datetime