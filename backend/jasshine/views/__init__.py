"""Módulos: página pública, inicio de sesión, gestión de usuarios y facturación."""


def registrar_modulos(app):
    from . import public, auth, inicio, usuarios, finanzas, api

    for bp in (public.bp, auth.bp, inicio.bp, usuarios.bp, finanzas.facturacion_bp, api.bp):
        app.register_blueprint(bp)
