from flask import render_template, redirect, url_for, session, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

from . import auth_bp
from .forms import RegisterForm, LoginForm
from recipes_app.extensions import db
from recipes_app.models.user import User

@auth_bp.route("/registrace/", methods = ["GET", "POST"])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        password = form.password.data
    
        if User.query.filter_by(username=username).first():
            flash("Uživatelské jméno je již obsazené.", "warning")
            return render_template("users/register.html", form=form)

        if User.query.filter_by(email=email).first():
            flash("E-mail je již registrován.", "warning")
            return render_template("users/register.html", form=form)
        
        user = User(username=username, 
                    email=email, 
                    password_hash=generate_password_hash(password))

        db.session.add(user)

        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            flash("Chyba při ukládání uživatele.", "danger")
            return render_template("users/register.html", form = form)

        flash(f"Registrace proběhla úspěšně. Můžeš se přihlásit.", "success")
        return redirect(url_for("auth_bp.login"))  
    
    return render_template("users/register.html", form = form)

@auth_bp.route("/login/", methods = ["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        username = form.user.data
        password = form.password.data

        user = User.query.filter_by(username=username).first()

        if user is None:
            flash("Uživatel neexistuje.", "warning")
            return render_template("users/login.html", form = form)
        
        if not check_password_hash(user.password_hash, password):
            flash("Nesprávné heslo.", "danger")
            return render_template("users/login.html", form=form)
        
        login_user(user)
        user.last_login = datetime.utcnow()
        db.session.commit()

        flash(f"Byl jsi přihlášen jako {user.username}", "success")
        return redirect(url_for("main_bp.homepage"))
           
    return render_template("users/login.html", form = form)

@auth_bp.route("/logout/")
@login_required
def logout():
    logout_user()
    flash("Byl jsi odhlášen.", "info")
    return redirect(url_for("auth_bp.login"))
