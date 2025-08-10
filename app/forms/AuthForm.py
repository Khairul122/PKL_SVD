from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length

class LoginForm(FlaskForm):
    username = StringField(
        'Username', 
        validators=[DataRequired(message='Username harus diisi')],
        render_kw={'class': 'input-group-field', 'placeholder': 'Masukkan username'}
    )
    
    password = PasswordField(
        'Password', 
        validators=[DataRequired(message='Password harus diisi')],
        render_kw={'class': 'input-group-field', 'placeholder': 'Masukkan password'}
    )
    
    submit = SubmitField(
        'Login',
        render_kw={'class': 'button primary expanded'}
    )