# Proyecto: Adopción de perros y gatos

Proyecto Django minimal pero funcional para gestionar publicaciones de adopción de perros y gatos.

Instrucciones rápidas (Windows):

1. Crear entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Migrar y crear superusuario:

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

3. Abrir http://127.0.0.1:8000/

Contenido:
- Aplicación `adopciones` con CRUD de animales.
- Registro e inicio de sesión.
- Plantillas en la carpeta `templates`.
