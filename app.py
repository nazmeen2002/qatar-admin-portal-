from flask import Flask
from config import Config
from extensions import db, bcrypt, jwt

# IMPORT MODELS (IMPORTANT)
from models import Admin, Opportunity

# IMPORT ROUTES
from routes.auth_routes import auth_bp
from routes.opportunity_routes import opp_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
jwt.init_app(app)

# REGISTER ROUTES
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(opp_bp, url_prefix="/opportunity")

@app.route("/")
def home():
    return {"message": "Backend running successfully"}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

