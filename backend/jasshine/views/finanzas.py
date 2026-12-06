"""Facturación: recibos e ingresos del negocio."""
from datetime import date, datetime, time

from flask import Blueprint, abort, flash, redirect, request, url_for

from ..helpers import panel
from ..models import Q, Recibo, db
from ..security import roles_requeridos

facturacion_bp = Blueprint("facturacion", __name__, url_prefix="/facturacion")

MESES_LARGOS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
                "septiembre", "octubre", "noviembre", "diciembre"]


def _inicio_mes():
    return datetime.combine(date.today().replace(day=1), time.min)


def _suma(col, *filtros):
    modelo = next(
        (model for model in db._models if getattr(model, col.name, None) is col),
        None,
    )
    if modelo is None:
        raise ValueError(f"No se encontró el modelo para el campo {col.name}.")
    expresion = Q()
    for filtro in filtros:
        expresion &= filtro
    return sum(float(getattr(documento, col.name) or 0)
               for documento in modelo.query.filter(expresion))


def _nombre_mes():
    h = date.today()
    return f"{MESES_LARGOS[h.month - 1].capitalize()} {h.year}"


# =============================================================== facturación
@facturacion_bp.route("/")
@roles_requeridos("admin")
def index():
    mes = _inicio_mes()
    recibos = Recibo.query.order_by("-fecha_emision").limit(100).all()
    facturado = _suma(Recibo.total, Q(fecha_emision__gte=mes), Q(estado__ne="Anulado"))
    emitidos = Recibo.query.filter(fecha_emision__gte=mes).count()
    por_cobrar = _suma(Recibo.total, Q(estado="Pendiente"))
    n_por_cobrar = Recibo.query.filter_by(estado="Pendiente").count()
    return panel("panel/facturacion.html", "Facturación", "Recibos e ingresos del negocio",
                 recibos=recibos, facturado=facturado, emitidos=emitidos,
                 por_cobrar=por_cobrar, n_por_cobrar=n_por_cobrar, mes=_nombre_mes())


@facturacion_bp.route("/<int:rid>/estado", methods=["POST"])
@roles_requeridos("admin")
def estado(rid):
    r = db.get_or_404(Recibo, rid)
    accion = request.form.get("accion")
    if r.estado != "Pendiente":
        flash("Ese recibo ya no está pendiente.", "error")
    elif accion == "pagar":
        r.estado = "Pagado"
        flash(f"Recibo #{r.id_recibo} marcado como pagado.", "ok")
    elif accion == "anular":
        r.estado = "Anulado"
        flash(f"Recibo #{r.id_recibo} anulado.", "info")
    else:
        abort(400)
    db.session.commit()
    return redirect(url_for("facturacion.index"))
