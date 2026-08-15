from sqlalchemy import BigInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from database.base_model import Base


class Vacancy(Base):
    __tablename__ = "vacancies"

    id: Mapped[int] = mapped_column(
        BigInteger, index=True, primary_key=True, autoincrement=True
    )
    title: Mapped[str] = mapped_column(String(256))
    employer: Mapped[str] = mapped_column(String(256))
    url: Mapped[str] = mapped_column(Text)
