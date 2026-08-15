from datetime import datetime

from pydantic import BaseModel

from modules.user.enums import UserRole


class UserModel(BaseModel):
    id: int
    username: str | None
    created_at: datetime
    role: UserRole = UserRole.USER

    cookies: str | None = None
    ai_token: str | None = None

    def to_db(self) -> dict:
        return self.model_dump()