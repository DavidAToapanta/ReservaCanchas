# pyrefly: ignore [missing-import]
from flask import Blueprint, jsonify, request

from services import reserva_services

bp = Blueprint('reserva', __name__, url_prefix='/api/reservas')


@bp.route('/', methods=['GET'])
def get_all():
    return jsonify(reserva_services.get_all())


@bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    reserva = reserva_services.get_by_id(id)
    if reserva is None:
        return jsonify({'error': 'Reserva no encontrada'}), 404
    return jsonify(reserva)


@bp.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        reserva = reserva_services.create(data)
        return jsonify(reserva), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@bp.route('/<int:id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        reserva = reserva_services.update(id, data)
        return jsonify(reserva)
    except ValueError as e:
        msg = str(e)
        if 'no encontrada' in msg.lower():
            return jsonify({'error': msg}), 404
        return jsonify({'error': msg}), 400


@bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    try:
        reserva_services.delete(id)
        return '', 204
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
