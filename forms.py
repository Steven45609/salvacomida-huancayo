from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, FloatField, DateField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange

class RegistroForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired(), Length(min=3, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=6)])
    rol = SelectField('Rol', choices=[('comercio','Comercio'),('beneficiario','Beneficiario')])
    submit = SubmitField('Registrarse')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    submit = SubmitField('Ingresar')

class DonacionForm(FlaskForm):
    producto = StringField('Producto', validators=[DataRequired(), Length(max=150)])
    cantidad_kg = FloatField('Cantidad (kg)', validators=[DataRequired(), NumberRange(min=0.1)])
    fecha_vencimiento = DateField('Fecha de vencimiento', validators=[DataRequired()])
    submit = SubmitField('Publicar donación')