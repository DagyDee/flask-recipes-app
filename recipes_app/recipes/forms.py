from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired

class RecipeForm(FlaskForm):
    title = StringField("Název receptu", validators=[DataRequired()], render_kw={"class": "form-control"})
    ingredients = TextAreaField("Ingredience", validators=[DataRequired()], render_kw={"class": "form-control", "rows": 5})
    instructions = TextAreaField("Postup", validators=[DataRequired()], render_kw={"class": "form-control", "rows": 7})
    submit = SubmitField("Uložit", render_kw={"class": "btn btn-outline-primary w-100"})
