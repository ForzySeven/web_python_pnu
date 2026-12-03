from datetime import datetime, timezone
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db

post_tags = db.Table(
    "post_tags",
    db.Column(
        "post_id", db.Integer, db.ForeignKey("posts.id"), primary_key=True
    ),
    db.Column(
        "tag_id", db.Integer, db.ForeignKey("tags.id"), primary_key=True
    ),
)


class Tag(db.Model):
  __tablename__ = "tags"

  id: so.Mapped[int] = so.mapped_column(primary_key=True)
  name: so.Mapped[str] = so.mapped_column(
      sa.String(50), unique=True, nullable=False
  )

  posts: so.Mapped[list["Post"]] = so.relationship(
      secondary=post_tags, back_populates="tags"
  )

  def __repr__(self):
    return f"<Tag(id={self.id}, name={self.name!r})>"


class Post(db.Model):
  __tablename__ = "posts"

  id: so.Mapped[int] = so.mapped_column(primary_key=True)
  title: so.Mapped[str] = so.mapped_column(sa.String(150), nullable=False)
  content: so.Mapped[str] = so.mapped_column(sa.Text, nullable=False)
  posted: so.Mapped[datetime] = so.mapped_column(
      sa.DateTime, default=lambda: datetime.now(timezone.utc)
  )
  category: so.Mapped[str] = so.mapped_column(
      sa.Enum("news", "publication", "tech", "other", name="post_category"),
      default="other",
      nullable=False,
  )
  is_active: so.Mapped[bool] = so.mapped_column(
      sa.Boolean, default=True, server_default=sa.text("1"), nullable=False
  )

  user_id: so.Mapped[int | None] = so.mapped_column(
      sa.ForeignKey("users.id"), nullable=True
  )
  author: so.Mapped["User | None"] = so.relationship(back_populates="posts")

  tags: so.Mapped[list["Tag"]] = so.relationship(
      secondary=post_tags, back_populates="posts"
  )

  def __repr__(self):
    return f"<Post(id={self.id}, title={self.title!r})>"