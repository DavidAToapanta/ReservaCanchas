# pyrefly: ignore [missing-import]
from datetime import date, time, datetime

from repositories import reserva_repository
from repositories import cliente_repository
from repositories import cancha_repository


def _parse_date(val):
    if isinstance(val, date):
        return val
    return datetime.strptime(val, '%Y-%m-%d').date()


def _parse_time(val):
    if isinstance(val, time):
        return val
    return datetime.strptime(val, '%H:%M').time()


def _parse_data(data):
    parsed = dict(data)
    parsed['fecha'] = _parse_date(data['fecha'])
    parsed['hora_inicio'] = _parse_time(data['hora_inicio'])
    parsed['hora_fin'] = _parse_time(data['hora_fin'])
    return parsed


def _hay_conflicto(cancha_id, fecha, hora_inicio, hora_fin, reserva_id=None):
    reservas = reserva_repository.get_all()
    fecha_dt = _parse_date(fecha)
    hora_inicio_dt = _parse_time(hora_inicio)
    hora_fin_dt = _parse_time(hora_fin)

    for r in reservas:
        if reserva_id is not None and r.id == reserva_id:
            continue
        if r.cancha_id != cancha_id:
            continue
        if r.fecha != fecha_dt:
            continue
        if not (hora_fin_dt <= r.hora_inicio or hora_inicio_dt >= r.hora_fin):
            return True
    return False


def get_all():
    return [r.to_dict() for r in reserva_repository.get_all()]


def get_by_id(id):
    reserva = reserva_repository.get_by_id(id)
    if reserva is None:
        return None
    return reserva.to_dict()


def create(data):
    required = ['fecha', 'hora_inicio', 'hora_fin', 'total', 'cliente_id', 'cancha_id']
    for field in required:
        if field not in data or data[field] is None:
            raise ValueError(f'El campo {field} es requerido')

    cliente = cliente_repository.get_by_id(data['cliente_id'])
    if cliente is None:
        raise ValueError('El cliente no existe')

    cancha = cancha_repository.get_by_id(data['cancha_id'])
    if cancha is None:
        raise ValueError('La cancha no existe')

    parsed = _parse_data(data)

    if parsed['hora_inicio'] >= parsed['hora_fin']:
        raise ValueError('La hora de inicio debe ser menor que la hora de fin')

    if _hay_conflicto(parsed['cancha_id'], parsed['fecha'], parsed['hora_inicio'], parsed['hora_fin']):
        raise ValueError('Ya existe una reserva para esa cancha en ese horario')

    return reserva_repository.create(parsed).to_dict()


def update(id, data):
    reserva = reserva_repository.get_by_id(id)
    if reserva is None:
        raise ValueError('Reserva no encontrada')

    required = ['fecha', 'hora_inicio', 'hora_fin', 'total', 'cliente_id', 'cancha_id']
    for field in required:
        if field not in data or data[field] is None:
            raise ValueError(f'El campo {field} es requerido')

    if data.get('cliente_id') != reserva.cliente_id:
        cliente = cliente_repository.get_by_id(data['cliente_id'])
        if cliente is None:
            raise ValueError('El cliente no existe')

    if data.get('cancha_id') != reserva.cancha_id:
        cancha = cancha_repository.get_by_id(data['cancha_id'])
        if cancha is None:
            raise ValueError('La cancha no existe')

    parsed = _parse_data(data)

    if parsed['hora_inicio'] >= parsed['hora_fin']:
        raise ValueError('La hora de inicio debe ser menor que la hora de fin')

    if _hay_conflicto(parsed['cancha_id'], parsed['fecha'], parsed['hora_inicio'], parsed['hora_fin'], reserva_id=id):
        raise ValueError('Ya existe una reserva para esa cancha en ese horario')

    return reserva_repository.update(reserva, parsed).to_dict()


def delete(id):
    reserva = reserva_repository.get_by_id(id)
    if reserva is None:
        raise ValueError('Reserva no encontrada')
    reserva_repository.delete(reserva)
