from app.extensions import db 
class TypeBuilding(db.Model): 
    id = db.Column(db.Integer, primary_key=True, autoincrement=True) 
    name = db.Column('Тип', db.String(50)) 
    
    buildings = db.relationship("Building", cascade='all, delete', back_populates="type_building") 
    
    def __init__(self, name): 
        self.name = name 
    
    def __repr__(self): 
        return f'\nid: {self.id}, Тип: {self.name}' 