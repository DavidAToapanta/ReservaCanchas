import decimal

from repositories import cancha_repository


def _validar_nombre(nombre):
    if not nombre or not nombre.strip():
        return False
    return True


def _validar_precio(precio):
    if precio is None:
        return False
    try:
        val = decimal.Decimal(str(precio))
        return val > 0
    except Exception:
        return False


def get_all():
    return [c.to_dict() for c in cancha_repository.get_all()]


def get_by_id(id):
    cancha = cancha_repository.get_by_id(id)
    if cancha is None:
        return None
    return cancha.to_dict()


def create(data):
    if not _validar_nombre(data.get('nombre')):
        raise ValueError('El campo nombre es requerido y no puede estar vacio')

    if not _validar_precio(data.get('precio_hora')):
        raise ValueError('El campo precio_hora es requerido y debe ser mayor a 0')

    return cancha_repository.create(data).to_dict()


def update(id, data):
    cancha = cancha_repository.get_by_id(id)
    if cancha is None:
        raise ValueError('Cancha no encontrada')

    if 'nombre' in data and not _validar_nombre(data['nombre']):
        raise ValueError('El campo nombre no puede estar vacio')

    if 'precio_hora' in data and not _validar_precio(data['precio_hora']):
        raise ValueError('El campo precio_hora debe ser mayor a 0')

    return cancha_repository.update(cancha, data).to_dict()


def delete(id):
    cancha = cancha_repository.get_by_id(id)
    if cancha is None:
        raise ValueError('Cancha no encontrada')

    if cancha.reservas:
        raise ValueError('No se puede eliminar una cancha con reservas asociadas')

    cancha_repository.delete(cancha)
