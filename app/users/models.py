import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db


class User(db.Model):
  __tablename__ = "users"

  id: so.Mapped[int] = so.mapped_column(primary_key=True)
  username: so.Mapped[str] = so.mapped_column(
      sa.String(64), unique=True, nullable=False
  )
  email: so.Mapped[str] = so.mapped_column(
      sa.String(120), unique=True, nullable=False
  )
  password: so.Mapped[str] = so.mapped_column(sa.String(256), nullable=False)

  posts: so.Mapped[list["Post"]] = so.relationship(back_populates="author")

  def __repr__(self):
    return f"<User(id={self.id}, username={self.username!r})>"