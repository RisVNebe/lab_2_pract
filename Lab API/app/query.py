from app.models.models import Country, City, Building, TypeBuilding
from .extensions import db
"""
def query():
    result_a = (db.session.query(
    Building.title.label("Здание"),
    Building.height.label("Высота")
  )
  .order_by(Building.height.desc())
  .all()
)   
    print(result_a)

    result_b = (db.session.query(
    Building.title.label("Здание"),
    Building.height.label("Высота")
  )
  .order_by(Building.height.desc())
  .all()
)   
    print(result_b)

    result_c = (db.session.query(
    Building.title.label("Здание"),
    Building.height.label("Высота")
  )
  .order_by(Building.height.desc())
  .all()
)   
    print(result_c)

    result_d = (db.session.query(
    Building.title.label("Здание"),
    Building.height.label("Высота")
  )
  .order_by(Building.height.desc())
  .all()
)   
    print(result_d)

    result_e = (db.session.query(
    Building.title.label("Здание"),
    Building.height.label("Высота")
  )
  .order_by(Building.height.desc())
  .all()
)   
    print(result_e)
"""