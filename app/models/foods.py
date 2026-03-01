from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


class Food(Base):
    __tablename__ = 'foods'

    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    name: Mapped[str]
    price: Mapped[int]
    image: Mapped[str]
    is_stock: Mapped[bool] = mapped_column(default=True)

    cotegory_id: Mapped[int] = mapped_column(ForeignKey('cotegory.id'))

    cotegory: Mapped['Cotegory'] = relationship(back_populates='foods')
