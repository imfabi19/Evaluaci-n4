# Evaluación IV - Programación Backend (TI3041)

API RESTful desarrollada con Django REST Framework para registrar alumnos y las asignaturas que aprobaron en cada semestre.

- **Alumno:** <Fabian Cid>

## Tecnologías

- Python
- Django
- Django REST Framework (autenticación por token)
- MariaDB (mysqlclient)

## Instalación

1. Crear y activar un entorno virtual:

```
python -m venv venv
venv\Scripts\activate
```

2. Instalar dependencias:

```
pip install -r requirements.txt
```

3. Crear la base de datos en MariaDB:

```sql
CREATE DATABASE evaluacion4;
```

4. Ajustar usuario y contraseña de MariaDB en `evaluacion4/settings.py`.

5. Aplicar migraciones y crear un usuario:

```
python manage.py migrate
python manage.py createsuperuser
```

6. Levantar el servidor:

```
python manage.py runserver
```

## Modelos

- **Alumno:** rut (único), nombres, apellidos, email (formato válido), carrera.
- **AsignaturaSemestre:** codigo, nombre, semestre, nota_final (entre 4.0 y 7.0) y alumno (FK con CASCADE). Un alumno no puede repetir el código de una asignatura (unicidad compuesta alumno + codigo).

## Autenticación

Todos los endpoints, excepto `/login`, requieren el header:

```
Authorization: Token <clave>
```

Sin token responden 401. Con un método no permitido responden 405.

## Endpoints

| Método | Ruta | Descripción | Códigos |
|---|---|---|---|
| POST | `/login` | Inicia sesión y devuelve token, usuario y user_id | 200, 400, 401 |
| POST | `/logout` | Elimina el token del usuario | 202 |
| POST / PUT | `/alumno/crear` | Crea un alumno | 201, 400 |
| GET | `/alumnos` | Lista los alumnos | 200 |
| GET | `/alumno/<id>/asignaturas` | Asignaturas aprobadas de un alumno | 200, 404 |
| PATCH | `/alumno/modificar/<id>` | Modifica un alumno (parcial) | 200, 400, 404 |
| DELETE | `/alumno/eliminar/<id>` | Elimina un alumno y sus asignaturas | 204, 404 |
| POST / PUT | `/asignatura/crear` | Registra una asignatura aprobada | 201, 400 |
| GET | `/asignaturas` | Lista las asignaturas aprobadas | 200 |
| PATCH | `/asignatura/modificar/<id>` | Modifica una asignatura (parcial) | 200, 400, 404 |
| DELETE | `/asignatura/eliminar/<id>` | Elimina una asignatura | 204, 404 |

## Seguridad

**Herramienta utilizada:** Claude (Anthropic)

**Prompt:**

> ¿Puedes ayudarme con recomendaciones de seguridad (al menos 3) para mi proyecto basado en Django REST Framework? Usa autenticación por token, tiene endpoints de login, logout y CRUD, y la base de datos es MariaDB.

**Recomendaciones obtenidas:**

1. Guardar la SECRET_KEY y las credenciales de la base de datos en variables de entorno (python-dotenv) en vez de escribirlas en settings.py.
2. Limitar los intentos de login (throttling) para evitar ataques de fuerza bruta.
3. Usar DEBUG = False y definir ALLOWED_HOSTS en producción.
4. Conectarse a MariaDB con un usuario con permisos mínimos, no con root.
5. Usar tokens con expiración (por ejemplo, simplejwt o knox), porque el token de DRF no expira.
6. Usar HTTPS en producción para que el token no viaje en texto plano.

**Recomendación implementada:** throttling del login (recomendación 2).

- **Archivo:** `alumnos_app/views.py`, clase `LoginThrottle` (hereda de `AnonRateThrottle`, límite de 5 intentos por minuto) y el decorador `@throttle_classes([LoginThrottle])` en la vista `login`.
- **Motivo:** `/login` es el único endpoint con `AllowAny`, así que sin un límite cualquiera podría probar contraseñas sin parar. Con el throttling, al sexto intento en un minuto la API responde 429 Too Many Requests. No cambia el funcionamiento de los demás endpoints.
