import os
from flask import Flask, render_template
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase
from .config import config

convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

metadata = MetaData(naming_convention=convention)


class Base(DeclarativeBase):
  metadata = metadata


db = SQLAlchemy(model_class=Base, metadata=metadata)
migrate = Migrate()


def create_app(config_name=None):
  if config_name is None:
    config_name = os.environ.get("FLASK_ENV", "default")

  app = Flask(__name__)
  app.config.from_object(config[config_name])
  app.config["SQLALCHEMY_ECHO"] = True

  db.init_app(app)
  migrate.init_app(app, db)

  from .views import register_main_routes

  register_main_routes(app)

  from .users import user_bp
  from .products import products_bp
  from .posts import post_bp

  app.register_blueprint(user_bp)
  app.register_blueprint(products_bp)
  app.register_blueprint(post_bp)

  @app.errorhandler(404)
  def not_found(e):
    return render_template("404.html"), 404

  return app