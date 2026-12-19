from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


class Supplier(Base):
    __tablename__ = "suppliers"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(40),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(60),
        unique=True,
        nullable=False
    )

    products: Mapped[list["Product"]] = relationship(
        back_populates="supplier"
    )
