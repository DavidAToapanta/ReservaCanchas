# pyrefly: ignore [missing-import]
from base_datos import db
from base_datos.models import Cancha


def get_all():
    return Cancha.query.all()


def get_by_id(id):
    return db.session.get(Cancha, id)


def create(data):
    cancha = Cancha(**data)
    db.session.add(cancha)
    db.session.commit()
    return cancha


def update(cancha, data):
    for key, value in data.items():
        setattr(cancha, key, value)
    db.session.commit()
    return cancha


def delete(cancha):
    db.session.delete(cancha)
    db.session.commit()
