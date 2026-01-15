
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Length, Email

class RegisterForm(FlaskForm):
    username = StringField("Uživatelské jméno", validators = [InputRequired(), Length(min=3, max=80)], 
                           render_kw={"class": "form-control"})
    email = StringField("E-mail", validators = [InputRequired(), Email(), Length(max=120)], 
                           render_kw={"class": "form-control"})
    password = PasswordField("Heslo", validators = [InputRequired(), Length(min=5)], 
                             render_kw={"class": "form-control"})
    submit = SubmitField("Odeslat", render_kw={"class": "btn btn-outline-primary w-100"})

class LoginForm(FlaskForm):
    user = StringField("Uživatelské jméno", validators = [InputRequired(), Length(min=3, max=80)], 
                           render_kw={"class": "form-control"})  # or email
    password = PasswordField("Heslo", validators = [InputRequired(), Length(min=5)], 
                             render_kw={"class": "form-control"})
    submit = SubmitField("Odeslat", render_kw={"class": "btn btn-outline-primary w-100"})    

