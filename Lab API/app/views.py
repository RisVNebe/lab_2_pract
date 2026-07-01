from flask import Blueprint, render_template
from app.models.models import TypeBuilding, Country, City, Building
from .extensions import db


main = Blueprint('main', __name__)

@main.route('/')
def index():
        QTBuilding = ( 
            db.session.query( 
                TypeBuilding.id, 
                TypeBuilding.name.label("Тип здания"), 
                db.func.min(Building.height).label("Минимальная Высота"),
                db.func.max(Building.height).label("Максимальная Высота"),
                db.func.avg(Building.height).label("Средняя Высота"),
            ) 
        .select_from(TypeBuilding)
        .join(Building, TypeBuilding.id == Building.type_building_id)
        .group_by(TypeBuilding.id, TypeBuilding.name)
        .order_by(TypeBuilding.id)
        
    )
        QCountry = ( 
            db.session.query( 
                Country.id, 
                Country.name.label("Страна"), 
            ) 
        .select_from(Country) 
    ) 
        QCity = ( 
            db.session.query( 
                City.id, 
                City.name.label("Город"), 
            ) 
        .select_from(City) 
    ) 
        QBuilding = ( 
            db.session.query( 
                Building.id, 
                Building.title.label("Название"),
                Building.height.label("Высота"),
                City.name.label("Город"),
                Country.name.label("Страна"),
                TypeBuilding.name.label("Тип")
            )
            .select_from(Building)
            .join(City)
            .join(Country, City.country_id == Country.id)
            .join(TypeBuilding)
            .order_by(Building.height.desc())
            .all()
    )
        
        
        return render_template(
            'index.html',
            type_buildings_head=QTBuilding.statement.columns.keys(), # названия столбцов 
            type_buildings_body=QTBuilding.all(), # содержимое таблицы 
            country_head=QCountry.statement.columns.keys(),
            country_body=QCountry.all(),
            city_head=QCity.statement.columns.keys(),
            city_body=QCity.all(),
            building_head= ['id','Здание', 'Высота', 'Город', 'Страна', 'Тип'],
            building_body= QBuilding
            ) 