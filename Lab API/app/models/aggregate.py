from app.models.country import Country 
from app.models.city import City 
from app.models.type_building import TypeBuilding 
from app.models.building import Building 
from app.extensions import db
from sqlalchemy import func, desc 
 
def get_all_buildings(): 
    query = ( 
        db.session.query( 
            Building.id, 
            Building.title, 
            TypeBuilding.name.label("type"), 
            Country.name.label("country"), 
            City.name.label("city"), 
            Building.year, 
            Building.height 
          ) 
        .select_from(Building) 
        .join(TypeBuilding) 
        .join(City) 
        .join(Country) 
    ) 
    results = query.all() 
    keys = query.statement.columns.keys()
    formatted_results = [ 
        {field_name: value for field_name, value in zip(keys, result)} 
        for result in results 
    ] 
    return formatted_results 


def get_stats_by_country():
    results = (
        db.session.query(
            Country.id,
            Country.name,
            func.avg(Building.height).label("avg_height"),
            func.max(Building.height).label("max_height"),
            func.min(Building.height).label("min_height"),
        )
        .join(City, City.country_id == Country.id)
        .join(Building, Building.city_id == City.id)
        .filter(Building.height.isnot(None))
        .group_by(Country.id, Country.name)
        .order_by(Country.name)
        .all()
    )
    return [
        {
            "id": r.id,
            "name": r.name,
            "avg_height": float(r.avg_height) if r.avg_height is not None else None,
            "max_height": float(r.max_height) if r.max_height is not None else None,
            "min_height": float(r.min_height) if r.min_height is not None else None,
        }
        for r in results
    ]

def get_stats_by_year():
    results = (
        db.session.query(
            Building.year,
            func.avg(Building.height).label("avg_height"),
            func.max(Building.height).label("max_height"),
            func.min(Building.height).label("min_height"),
        )
        .filter(Building.height.isnot(None), Building.year.isnot(None))
        .group_by(Building.year)
        .order_by(Building.year)
        .all()
    )
    return [
        {
            "id": r.year,
            "name": str(r.year),
            "avg_height": float(r.avg_height) if r.avg_height is not None else None,
            "max_height": float(r.max_height) if r.max_height is not None else None,
            "min_height": float(r.min_height) if r.min_height is not None else None,
        }
        for r in results
    ]

def get_stats_by_type():
    results = (
        db.session.query(
            TypeBuilding.id,
            TypeBuilding.name,
            func.avg(Building.height).label("avg_height"),
            func.max(Building.height).label("max_height"),
            func.min(Building.height).label("min_height"),
        )
        .join(Building, Building.type_building_id == TypeBuilding.id)
        .filter(Building.height.isnot(None))
        .group_by(TypeBuilding.id, TypeBuilding.name)
        .order_by(TypeBuilding.name)
        .all()
    )
    return [
        {
            "id": r.id,
            "name": r.name,
            "avg_height": float(r.avg_height) if r.avg_height is not None else None,
            "max_height": float(r.max_height) if r.max_height is not None else None,
            "min_height": float(r.min_height) if r.min_height is not None else None,
        }
        for r in results
    ]