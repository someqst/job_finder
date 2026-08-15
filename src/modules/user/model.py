from datetime import datetime

from sqlalchemy import BigInteger, DateTime, LargeBinary, String
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from core.config import get_encrypter
from database.base_model import Base
from modules.user.enums import UserRole


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, index=True, primary_key=True)
    username: Mapped[str | None] = mapped_column(String(256), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    role: Mapped[UserRole] = mapped_column(SQLEnum(UserRole), default=UserRole.USER)
    cookies: Mapped[bytes | None] = mapped_column(LargeBinary, nullable=True)

    ai_token: Mapped[bytes | None] = mapped_column(LargeBinary, nullable=True)

    @property
    def decrypted_ai_token(self):
        encrypter = get_encrypter()
        return encrypter.decrypt_token(self.ai_token)

    @property
    def decrypted_cookies(self):
        encrypter = get_encrypter()
        return encrypter.decrypt_token(self.cookies)
