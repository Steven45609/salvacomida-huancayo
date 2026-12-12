from flask import Flask
from flask_login import LoginManager
from models import db, Usuario
from routes import bp
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'cambia-esta-clave-en-produccion')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///salvacomida.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
app.register_blueprint(bp)

login_manager = LoginManager(app)
login_manager.login_view = 'main.login'

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(Usuario, int(user_id))

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)