from sqlalchemy import Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


class Product(Base):
    __tablename__ = "products"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    price: Mapped[int] = mapped_column(
        Float,
        nullable=False,
        default=0
    )

    stock: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    discounted_price: Mapped[float | None] = mapped_column(
        Float,
        default=None,
        nullable=True
    )

    supplier_id: Mapped["int"] = mapped_column(
        ForeignKey(
            "suppliers.id",
        ),
        nullable=False
    )

    supplier: Mapped["Supplier"] = relationship(
        back_populates="products"
    )