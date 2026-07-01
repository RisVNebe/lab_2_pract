from app.models.models import TypeBuilding
from .extensions import db

def create():
    item = TypeBuilding('Небоскрёб')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Антенная мачта')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Бетонная башня')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Радиомачта')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Гиперболоидная башня')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Дымовая труба')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Решётчатая мачта')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Башня')
    db.session.add(item)
    db.session.commit()
    item = TypeBuilding('Мост')
    db.session.add(item)

    
    db.session.commit()

def read():
   query = TypeBuilding.query.all()
   print(query)

def __repr__(self):
        return f'\nid: {self.id}, Тип: {self.name}'

def update():
    (TypeBuilding.query.filter(TypeBuilding.name == 'Мост')
             .update({TypeBuilding.name: "Мосты"})
    )             
    db.session.commit()

    query = TypeBuilding.query.all()
    print(query)

def delete():
    TypeBuilding.query.filter(TypeBuilding.id == 9).delete()
     
    db.session.commit()

    query = TypeBuilding.query.all()
    print(query)
   