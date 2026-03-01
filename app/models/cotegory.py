from sqlalchemy.orm import Mapped, mapped_column,relationship
from app.database.base import Base
from typing import List

class Cotegory(Base):
    __tablename__ = 'cotegory'

    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    name: Mapped[str]
    description: Mapped[str]

    foods: Mapped[List['Food']] = relationship(back_populates='cotegory')