from . import db
from datetime import datetime


class Cliente(db.Model):
    __tablename__ = 'cliente'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(150))

    reservas = db.relationship('Reserva', backref='cliente', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'telefono': self.telefono,
            'email': self.email
        }


class Cancha(db.Model):
    __tablename__ = 'cancha'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # Fútbol, básquet, tenis, etc.
    precio_hora = db.Column(db.Numeric(10, 2), nullable=False)
    estado = db.Column(db.String(30), default='disponible')  # disponible, mantenimiento

    reservas = db.relationship('Reserva', backref='cancha', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'tipo': self.tipo,
            'precio_hora': self.precio_hora,
            'estado': self.estado
        }


class Reserva(db.Model):
    __tablename__ = 'reserva'

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, nullable=False)
    hora_inicio = db.Column(db.Time, nullable=False)
    hora_fin = db.Column(db.Time, nullable=False)
    estado = db.Column(db.String(30), default='pendiente')  # pendiente, confirmada, cancelada
    total = db.Column(db.Numeric(10, 2), nullable=False)

    cliente_id = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)
    cancha_id = db.Column(db.Integer, db.ForeignKey('cancha.id'), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'fecha': self.fecha,
            'hora_inicio': self.hora_inicio,
            'hora_fin': self.hora_fin,
            'estado': self.estado,
            'total': self.total,
            'cliente_id': self.cliente_id,
            'cancha_id': self.cancha_id
        }