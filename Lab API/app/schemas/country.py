from app.models.country import Country
from app.extensions import ma, db 
class CountrySchema(ma.SQLAlchemyAutoSchema): 
    class Meta: 
        model = Country
type_building_schema = CountrySchema() 
type_buildings_schema = CountrySchema(many=True) 