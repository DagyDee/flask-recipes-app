from flask import redirect, url_for, render_template, flash
from flask_login import login_required, current_user

from . import recipes_bp
from .forms import RecipeForm
from recipes_app.extensions import db
from recipes_app.models.recipe import Recipe

@recipes_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    form = RecipeForm()
    if form.validate_on_submit():
        recipe = Recipe(title=form.title.data, 
                        ingredients=form.ingredients.data,
                        instructions=form.instructions.data,
                        user_id=current_user.id)
        try:
            db.session.add(recipe)
            db.session.commit()
            flash("Recept byl úspěšně vytvořen.", "success")
            return redirect(url_for("recipes_bp.list_recipes"))
        except Exception:
            db.session.rollback()
            flash("Při ukládání receptu došlo k chybě.", "danger")

    return render_template("recipes/create.html", form=form)

@recipes_bp.route("/list")
@login_required
def list_recipes():
    recipes = Recipe.query.filter_by(user_id=current_user.id).order_by(Recipe.id.desc()).all()
    return render_template("recipes/list.html", recipes = recipes)
