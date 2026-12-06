# JASSHINE: inicio de sesión, gestión de usuarios y facturación

Trabajo individual de Andrés Felipe Rodríguez Mora. Estos módulos provienen del proyecto grupal JASSHINE (lavadero de motos).
Python (Flask), SQLAlchemy y MySQL.

## Requisitos
- Python 3.10 o superior
- MySQL Server 8 (y MySQL Workbench)
- Git

## Cómo ejecutarlo (Windows)
1. Clonar el repositorio y entrar a la carpeta.
2. En MySQL Workbench, abrir `database/Base_de_datos-workbench.sql` y ejecutar todo el script.
3. Copiar `.env.example` como `.env` y escribir la clave de MySQL en `MYSQL_PASSWORD`:

       copy .env.example .env
       notepad .env

4. Crear el entorno, instalar y ejecutar:

       py -m venv .venv
       .venv\Scripts\python -m pip install -r requirements.txt
       .venv\Scripts\python app.py

5. Abrir http://127.0.0.1:5000

## Usuarios de prueba
| Rol | Correo | Contraseña |
|---|---|---|
| Admin | admin@jasshine.co | Admin12345 |
| Cliente | cliente1@jasshine.co | Cliente12345 |
| Empleado | trabajador1@jasshine.co | Trabajador12345 |

En el login se debe elegir el rol antes de ingresar.

## Módulos
- Página principal (landing), registro, inicio y cierre de sesión, recuperación de contraseña (el enlace sale en la terminal).
- Gestión de usuarios (admin): crear, listar, editar y eliminar. Una cuenta con historial se inactiva en vez de borrarse.
- Facturación (admin): resumen y listado de recibos, marcar como pagado o anular.

## Arquitectura MVC
- Modelo: `backend/jasshine/models.py`
- Vista: `frontend/templates/`
- Controlador: `backend/jasshine/views/`

![Autenticación](DIAGRAMAS_MVC/AUTENTICACION.jpg)
![Facturación](DIAGRAMAS_MVC/FACTURACION.jpg)
![Inicio](DIAGRAMAS_MVC/INICIO.jpg)
![Gestión de usuarios](DIAGRAMAS_MVC/USUARIOS.jpg)
