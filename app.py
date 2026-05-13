import os 
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from flask import Flask
from base_datos import _init_db
import base_datos.models
from routes.cliente_routes import bp as cliente_bp
from routes.cancha_routes import bp as cancha_bp
from routes.reserva_routes import bp as reserva_bp 

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'clave-secreet')
_init_db(app)

app.register_blueprint(cliente_bp)
app.register_blueprint(cancha_bp)
app.register_blueprint(reserva_bp)


@app.route("/")
def hello_world():
    return "Hola Mundo"

if __name__ == "__main__":
    app.run(debug=True)
