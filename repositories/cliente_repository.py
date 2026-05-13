# pyrefly: ignore [missing-import]
from base_datos import db
from base_datos.models import Cliente


def get_all():
    return Cliente.query.all()


def get_by_id(id):
    return db.session.get(Cliente, id)


def create(data):
    cliente = Cliente(**data)
    db.session.add(cliente)
    db.session.commit()
    return cliente


def update(cliente, data):
    for key, value in data.items():
        setattr(cliente, key, value)
    db.session.commit()
    return cliente


def delete(cliente):
    db.session.delete(cliente)
    db.session.commit()
