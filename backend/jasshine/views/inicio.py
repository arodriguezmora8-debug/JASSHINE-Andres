"""Página a la que se llega después de iniciar sesión."""
from flask import Blueprint, redirect, url_for

from ..helpers import panel
from ..security import login_required, usuario_actual

bp = Blueprint("inicio", __name__, url_prefix="/inicio")


@bp.route("/")
@login_required
def index():
    if usuario_actual().rol == "admin":
        return redirect(url_for("usuarios.index"))
    return panel("panel/mi_cuenta.html", "Mi cuenta", "Sesión iniciada")
