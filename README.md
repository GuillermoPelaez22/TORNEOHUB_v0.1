# TorneoHub (versión reducida)

Proyecto Django con 3 modelos (Deporte, Equipo y Torneo) y un CRUD completo para cada uno.

## Puesta en marcha

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py generar_datos
python manage.py runserver
```

Para volver a arrancarlo de nuevo:
```bash
source venv/bin/activate
python manage.py runserver
```

Abre http://127.0.0.1:8000/

## Enlaces para comprobar cada CRUD

| Modelo | Leer y buscar | Crear | Actualizar | Eliminar |
|--------|---------------|-------|------------|----------|
| Deporte | /deportes/ | /deportes/nuevo/ | /deportes/1/editar/ | /deportes/1/eliminar/ |
| Equipo | /equipos/ | /equipos/nuevo/ | /equipos/1/editar/ | /equipos/1/eliminar/ |
| Torneo | /torneos/ | /torneos/nuevo/ | /torneos/1/editar/ | /torneos/1/eliminar/ |

## Búsqueda avanzada (3 campos)

- Deporte: nombre, descripción, mínimo de jugadores.
- Equipo: nombre, ciudad, deporte.
- Torneo: nombre, estado, empieza desde.

## Validaciones (visibles en el formulario)

| Formulario | Campo | Regla |
|------------|-------|-------|
| Deporte | nombre | Al menos 3 caracteres |
| Deporte | jugadores por equipo | Entre 1 y 30 |
| Equipo | nombre | Al menos 3 caracteres |
| Equipo | ciudad | No puede contener números |
| Torneo | nombre | Al menos 3 caracteres |
| Torneo | fecha de fin | No puede ser anterior a la de inicio |

## Widgets

| Formulario | Widget distinto |
|------------|-----------------|
| Deporte | `Textarea` (descripción) y `NumberInput` (jugadores) |
| Equipo | `Select` (deporte) y `ClearableFileInput` (escudo) |
| Torneo | `RadioSelect` (estado), `DateInput` (fechas) y `ClearableFileInput` (reglamento) |
| Búsqueda de torneos | `Select` (estado) y `DateInput` |

## Subida de archivos

El escudo del equipo (imagen) y el reglamento del torneo (archivo) se guardan en `media/` y se muestran en sus listados.

## Estructura

- `torneos/models.py`: los 3 modelos.
- `torneos/forms.py`: formularios, widgets y validaciones.
- `torneos/views.py`: una función por cada operación (lista, crear, editar, eliminar).
- `torneos/urls.py`: las rutas de cada operación.
- `torneos/templates/torneos/`: `base.html` y una plantilla por pantalla.
- `torneos/management/commands/generar_datos.py`: datos de ejemplo con Faker.
