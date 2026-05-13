# pyrefly: ignore [missing-import]
from base_datos import db
from base_datos.models import Reserva


def get_all():
    return Reserva.query.all()


def get_by_id(id):
    return db.session.get(Reserva, id)


def create(data):
    reserva = Reserva(**data)
    db.session.add(reserva)
    db.session.commit()
    return reserva


def update(reserva, data):
    for key, value in data.items():
        setattr(reserva, key, value)
    db.session.commit()
    return reserva


def delete(reserva):
    db.session.delete(reserva)
    db.session.commit()
