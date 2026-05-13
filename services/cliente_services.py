# services/cliente_services.py

import re
from repositories import cliente_repository


def _validar_email(email):
    if email is None or email == "":
        return True

    pattern = r'^[^@\s]+@[^@\s]+\.[^@\s]+$'
    return bool(re.match(pattern, email))


def _validar_nombre(nombre):
    if not nombre or not nombre.strip():
        return False
    return True


def get_all():
    return [c.to_dict() for c in cliente_repository.get_all()]


def get_by_id(id):
    cliente = cliente_repository.get_by_id(id)

    if cliente is None:
        return None

    return cliente.to_dict()


def create(data):
    if not _validar_nombre(data.get('nombre')):
        raise ValueError('El campo nombre es requerido y no puede estar vacío')

    if not _validar_email(data.get('email')):
        raise ValueError('El formato del email no es válido')

    cliente = cliente_repository.create(data)

    return cliente.to_dict()


def update(id, data):
    cliente = cliente_repository.get_by_id(id)

    if cliente is None:
        raise ValueError('Cliente no encontrado')

    if 'nombre' in data and not _validar_nombre(data['nombre']):
        raise ValueError('El campo nombre no puede estar vacío')

    if 'email' in data and not _validar_email(data['email']):
        raise ValueError('El formato del email no es válido')

    cliente_actualizado = cliente_repository.update(cliente, data)

    return cliente_actualizado.to_dict()


def delete(id):
    cliente = cliente_repository.get_by_id(id)

    if cliente is None:
        raise ValueError('Cliente no encontrado')

    if cliente.reservas:
        raise ValueError('No se puede eliminar un cliente con reservas asociadas')

    cliente_repository.delete(cliente)

    return {'mensaje': 'Cliente eliminado correctamente'}