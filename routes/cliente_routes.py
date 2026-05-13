# pyrefly: ignore [missing-import]
from flask import Blueprint, jsonify, request

from services import cliente_services

bp = Blueprint('cliente', __name__, url_prefix='/api/clientes')


@bp.route('/', methods=['GET'])
def get_all():
    return jsonify(cliente_services.get_all())


@bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    cliente = cliente_services.get_by_id(id)
    if cliente is None:
        return jsonify({'error': 'Cliente no encontrado'}), 404
    return jsonify(cliente)


@bp.route('/', methods=['POST'])
def create():
    try:
        data = request.get_json()
        cliente = cliente_services.create(data)
        return jsonify(cliente), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@bp.route('/<int:id>', methods=['PUT'])
def update(id):
    try:
        data = request.get_json()
        cliente = cliente_services.update(id, data)
        return jsonify(cliente)
    except ValueError as e:
        msg = str(e)
        if 'no encontrado' in msg.lower():
            return jsonify({'error': msg}), 404
        return jsonify({'error': msg}), 400


@bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    try:
        cliente_services.delete(id)
        return '', 204
    except ValueError as e:
        msg = str(e)
        if 'reservas' in msg.lower():
            return jsonify({'error': msg}), 409
        return jsonify({'error': msg}), 400
