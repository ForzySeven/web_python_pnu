from datetime import datetime, timezone
from flask import flash, redirect, render_template, request, url_for
from sqlalchemy.orm import joinedload, selectinload
from app import db
from . import post_bp
from .forms import PostForm
from .models import Post, Tag


@post_bp.route("/")
def all_posts():
  stmt = (
      db.select(Post)
      .options(joinedload(Post.author), selectinload(Post.tags))
      .where(Post.is_active == True)
      .order_by(Post.posted.desc())
  )
  posts = db.session.scalars(stmt).all()
  return render_template("posts.html", posts=posts)


@post_bp.route("/create", methods=["GET", "POST"])
def create_post():
  form = PostForm()
  if form.validate_on_submit():
    posted_dt = form.publish_date.data or datetime.now(timezone.utc)
    selected_tags = db.session.scalars(
        db.select(Tag).where(Tag.id.in_(form.tags.data or []))
    ).all()

    new_post = Post(
        title=form.title.data,
        content=form.content.data,
        is_active=form.enabled.data,
        posted=posted_dt,
        category=form.category.data,
        user_id=form.author_id.data,
        tags=selected_tags,
    )
    db.session.add(new_post)
    db.session.commit()
    flash("Post added successfully", "success")
    return redirect(url_for("posts.all_posts"))

  return render_template(
      "add_post.html", form=form, form_title="Створити новий пост"
  )


@post_bp.route("/<int:id>")
def detail_post(id):
  stmt = (
      db.select(Post)
      .options(joinedload(Post.author), selectinload(Post.tags))
      .where(Post.id == id)
  )
  post = db.session.scalar(stmt)
  if post is None:
    from flask import abort

    abort(404)
  return render_template("detail_post.html", post=post)


@post_bp.route("/<int:id>/update", methods=["GET", "POST"])
def update_post(id):
  post = db.get_or_404(Post, id)
  form = PostForm(obj=post)

  if request.method == "GET":
    form.enabled.data = post.is_active
    form.publish_date.data = post.posted
    form.author_id.data = post.user_id
    form.tags.data = [t.id for t in post.tags]

  if form.validate_on_submit():
    post.title = form.title.data
    post.content = form.content.data
    post.category = form.category.data
    post.is_active = form.enabled.data
    post.user_id = form.author_id.data
    if form.publish_date.data:
      post.posted = form.publish_date.data

    post.tags = db.session.scalars(
        db.select(Tag).where(Tag.id.in_(form.tags.data or []))
    ).all()

    db.session.commit()
    flash("Post updated successfully", "success")
    return redirect(url_for("posts.detail_post", id=post.id))

  return render_template(
      "add_post.html", form=form, form_title="Редагувати пост", post=post
  )


@post_bp.route("/<int:id>/delete", methods=["GET", "POST"])
def delete_post(id):
  post = db.get_or_404(Post, id)

  if request.method == "POST":
    db.session.delete(post)
    db.session.commit()
    flash("Post deleted successfully", "info")
    return redirect(url_for("posts.all_posts"))

  return render_template("delete_confirm.html", post=post)