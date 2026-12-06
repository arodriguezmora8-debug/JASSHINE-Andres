"""Reglas usadas al eliminar usuarios: quien tiene historial se inactiva, no se borra."""
from .models import Comision, Reserva, Servicio


def tiene_historial_empleado(emp):
    return (
        Servicio.query.filter_by(id_empleado=emp.id_empleado).first() is not None
        or Reserva.query.filter_by(id_empleado=emp.id_empleado).first() is not None
        or Comision.query.filter_by(id_empleado=emp.id_empleado).first() is not None
    )


def tiene_historial_cliente(cli):
    return Reserva.query.filter_by(id_cliente=cli.id_cliente).first() is not None
