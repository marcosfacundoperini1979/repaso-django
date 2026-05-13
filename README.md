# 🎓 Curso Interactivo de Django

¡Bienvenido al curso interactivo de Django! Este proyecto es una plataforma educativa donde puedes aprender Django de forma práctica mediante lecciones y ejercicios interactivos.

## 🚀 Características

- **Categorías**: Organización del contenido por temas
- **Lecciones**: Contenido educativo estructurado
- **Ejercicios Interactivos**: Preguntas de opción múltiple con retroalimentación inmediata
- **Panel de Administración**: Gestiona fácilmente el contenido del curso
- **Diseño Responsivo**: Interfaz moderna y adaptable a dispositivos móviles

## 📋 Requisitos

- Python 3.8 o superior
- Django 4.0 o superior

## 🛠️ Instalación

1. Clona este repositorio:
```bash
git clone <url-del-repositorio>
cd curso-django
```

2. Instala las dependencias:
```bash
pip install django
```

3. Aplica las migraciones:
```bash
python manage.py migrate
```

4. (Opcional) Crea datos de ejemplo:
```bash
python crear_datos_ejemplo.py
```

5. Crea un superusuario para acceder al panel de administración:
```bash
python manage.py createsuperuser
```

6. Ejecuta el servidor de desarrollo:
```bash
python manage.py runserver
```

7. Abre tu navegador y visita:
   - Sitio principal: http://localhost:8000
   - Panel de administración: http://localhost:8000/admin

## 📁 Estructura del Proyecto

```
curso_django/
├── curso_django/          # Configuración del proyecto
│   ├── settings.py        # Configuración principal
│   ├── urls.py            # Enrutamiento principal
│   └── ...
├── basics/                # Aplicación principal del curso
│   ├── models.py          # Modelos (Categoria, Leccion, Ejercicio)
│   ├── views.py           # Vistas basadas en clases y funciones
│   ├── forms.py           # Formularios
│   ├── urls.py            # Enrutamiento de la app
│   ├── admin.py           # Configuración del admin
│   └── templates/basics/  # Plantillas HTML
├── static/                # Archivos estáticos
├── templates/             # Plantillas globales
├── manage.py              # Utilidad de gestión
└── crear_datos_ejemplo.py # Script para datos de prueba
```

## 🎯 Cómo Usar

1. **Explorar el curso**: Navega por las categorías y lecciones desde la página de inicio
2. **Estudiar**: Lee el contenido de cada lección
3. **Practicar**: Resuelve los ejercicios interactivos
4. **Recibir feedback**: Obtén retroalimentación inmediata sobre tus respuestas
5. **Administrar**: Usa el panel de administración para agregar/editar contenido

## 📝 Modelos Principales

- **Categoria**: Agrupa lecciones por temas
- **Leccion**: Contiene el contenido educativo
- **Ejercicio**: Preguntas interactivas con opciones múltiples

## 🔧 Personalización

Puedes personalizar el curso modificando:
- Los colores en `templates/basics/base.html`
- El contenido desde el panel de administración
- Agregar nuevas funcionalidades en `views.py`

## 📄 Licencia

Este proyecto es de código abierto y está disponible para fines educativos.

---

¡Disfruta aprendiendo Django! 🎉
