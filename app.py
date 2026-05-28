from flask import Flask
from flask_cors import CORS
from config import Config

# Import Blueprints
from routes.auth_routes import auth_bp
from routes.donor_routes import donor_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    CORS(app) # Enable CORS for all routes
    
    # Register Blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(donor_bp, url_prefix='/api/donors')
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
