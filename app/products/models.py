from datetime import datetime
import sqlalchemy as sa
from sqlalchemy import func
import sqlalchemy.orm as so
from app import db


class Category(db.Model):
    __tablename__ = "categories"

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(
     sa.String(100), nullable=False, unique=True
    )

    products: so.Mapped[list["Product"]] = so.relationship(
     back_populates="category"
    )

    def __repr__(self):
        return f"<Category(id={self.id}, name={self.name!r})>"


class Product(db.Model):
  __tablename__ = "products"

  id: so.Mapped[int] = so.mapped_column(primary_key=True)
  name: so.Mapped[str] = so.mapped_column(sa.String(100), nullable=False)
  price: so.Mapped[float] = so.mapped_column(sa.Float, nullable=False)
  active: so.Mapped[bool] = so.mapped_column(
      sa.Boolean, nullable=False, default=True
  )
  created_at: so.Mapped[datetime] = so.mapped_column(
      sa.DateTime(timezone=True), nullable=False, server_default=func.now()
  )
  category_id: so.Mapped[int | None] = so.mapped_column(
      sa.ForeignKey("categories.id"), nullable=True
  )

  category: so.Mapped["Category | None"] = so.relationship(
      back_populates="products"
  )

  def __repr__(self):
    return f"<Product(id={self.id}, name={self.name!r}, price={self.price})>"