from recipes_app.extensions import db
from flask_login import UserMixin
from datetime import datetime

from recipes_app.extensions import login_manager

class User(db.Model, UserMixin):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    active = db.Column(db.Boolean, default=True)
    recipes = db.relationship("Recipe", backref="user", lazy=True)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))