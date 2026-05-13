# pyrefly: ignore [missing-import]
from flask import Blueprint, jsonify, request

from services import cancha_services

bp = Blueprint('cancha', __name__, url_prefix='/api/canchas')


@bp.route('/', methods=['GET'])
def get_all():
    return jsonify(cancha_services.get_all())


@bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    cancha = cancha_services.get_by_id(id)
    if cancha is None:
        return jsonify({'error': 'Cancha no encontrada'}), 404
    return jsonify(cancha)


@bp.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        cancha = cancha_services.create(data)
        return jsonify(cancha), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@bp.route('/<int:id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        cancha = cancha_services.update(id, data)
        return jsonify(cancha)
    except ValueError as e:
        msg = str(e)
        if 'no encontrada' in msg.lower():
            return jsonify({'error': msg}), 404
        return jsonify({'error': msg}), 400


@bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    try:
        cancha_services.delete(id)
        return '', 204
    except ValueError as e:
        msg = str(e)
        if 'reservas' in msg.lower():
            return jsonify({'error': msg}), 409
        return jsonify({'error': msg}), 400
