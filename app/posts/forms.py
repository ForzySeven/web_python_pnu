from flask_wtf import FlaskForm
from wtforms import (
    BooleanField,
    DateTimeLocalField,
    SelectField,
    SelectMultipleField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Length, Optional
from app import db
from app.posts.models import Tag
from app.users.models import User


class PostForm(FlaskForm):
  title = StringField(
      "Заголовок", validators=[DataRequired(), Length(min=2, max=150)]
  )
  content = TextAreaField("Текст поста", validators=[DataRequired()])
  category = SelectField(
      "Категорія",
      choices=[
          ("news", "Новини"),
          ("publication", "Публікація"),
          ("tech", "Технології"),
          ("other", "Інше"),
      ],
  )
  author_id = SelectField("Автор", coerce=int, validators=[DataRequired()])
  tags = SelectMultipleField("Теги", coerce=int, validators=[Optional()])
  publish_date = DateTimeLocalField(
      "Дата публікації", format="%Y-%m-%dT%H:%M", validators=[Optional()]
  )
  enabled = BooleanField("Активний", default=True)
  submit = SubmitField("Зберегти пост")

  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    users = db.session.scalars(db.select(User).order_by(User.id)).all()
    self.author_id.choices = [(u.id, u.username) for u in users]

    tags_list = db.session.scalars(db.select(Tag).order_by(Tag.name)).all()
    self.tags.choices = [(t.id, t.name) for t in tags_list]