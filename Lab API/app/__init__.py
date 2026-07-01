from flask import Flask 
from .routes import title, building 
from .extensions import db 
from .config import DevelopmentConfig 
# Импортируем маршруты 
from app.routes import title
# Импортируем маршруты 
from .routes import title, building, aggregate 
def create_app(): 
    app = Flask(__name__) 
    app.config.from_object(DevelopmentConfig) 
    # Инициализация расширений 
    db.init_app(app) 
    # Регистрация Blueprint-ов 
    app.register_blueprint(title.bp_title, url_prefix="/api/v1/title") 

    app.register_blueprint(building.building_bp, url_prefix="/api/v1/buildings") 
    app.register_blueprint(aggregate.aggregate_bp, url_prefix="/api/v1/aggregate") 
    
    app.json.ensure_ascii = False 
    return app 

