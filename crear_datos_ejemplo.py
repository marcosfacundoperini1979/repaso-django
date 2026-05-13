#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'curso_django.settings')
django.setup()

from basics.models import Categoria, Leccion, Ejercicio

# Crear categorías
cat1 = Categoria.objects.create(
    nombre="Introducción a Django",
    descripcion="Aprende los conceptos básicos de Django: qué es, cómo instalarlo y tu primer proyecto."
)

cat2 = Categoria.objects.create(
    nombre="Modelos y Base de Datos",
    descripcion="Domina los modelos de Django, ORM y las migraciones para gestionar tu base de datos."
)

cat3 = Categoria.objects.create(
    nombre="Vistas y Templates",
   descripcion="Crea vistas dinámicas y plantillas HTML para mostrar tus datos de forma atractiva."
)

# Crear lecciones para la categoría 1
leccion1 = Leccion.objects.create(
    titulo="¿Qué es Django?",
    contenido="""Django es un framework web de alto nivel en Python que fomenta el desarrollo rápido y el diseño limpio.

Características principales:
- Framework MVC (Modelo-Vista-Controlador)
- ORM integrado para trabajar con bases de datos
- Sistema de plantillas potente
- Panel de administración automático
- Seguridad incorporada (CSRF, XSS, SQL Injection)
- Escalable y utilizado por grandes empresas""",
    categoria=cat1,
    orden=1
)

leccion2 = Leccion.objects.create(
    titulo="Instalación y Primer Proyecto",
    contenido="""Para instalar Django, usa pip:

pip install django

Para crear un nuevo proyecto:

django-admin startproject mi_proyecto

Esto crea la estructura básica del proyecto con:
- manage.py: utilidad de línea de comandos
- settings.py: configuración del proyecto
- urls.py: enrutamiento de URLs
- wsgi.py/asgi.py: puntos de entrada para servidores""",
    categoria=cat1,
    orden=2
)

# Crear ejercicios para la lección 1
Ejercicio.objects.create(
    leccion=leccion1,
    pregunta="¿Qué tipo de framework es Django?",
    opcion_correcta="MVC (Modelo-Vista-Controlador)",
    opciones_incorrectas="MVP, MVVM, Singleton",
    explicacion="Django sigue el patrón MVC, aunque en su documentación lo llaman MVT (Modelo-Vista-Template)."
)

Ejercicio.objects.create(
    leccion=leccion1,
    pregunta="¿En qué lenguaje está escrito Django?",
    opcion_correcta="Python",
    opciones_incorrectas="Java, Ruby, JavaScript",
    explicacion="Django está escrito completamente en Python y se utiliza para desarrollar aplicaciones web en este lenguaje."
)

# Crear ejercicios para la lección 2
Ejercicio.objects.create(
    leccion=leccion2,
    pregunta="¿Qué comando se usa para crear un nuevo proyecto Django?",
    opcion_correcta="django-admin startproject",
    opciones_incorrectas="python manage.py new, django create, start django",
    explicacion="El comando correcto es 'django-admin startproject nombre_proyecto'."
)

# Crear lecciones para la categoría 2
leccion3 = Leccion.objects.create(
    titulo="Introducción a los Modelos",
    contenido="""Los modelos en Django son clases Python que definen la estructura de tus datos.

Ejemplo básico:

class Persona(models.Model):
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    email = models.EmailField()
    
    def __str__(self):
        return self.nombre

Cada modelo se convierte en una tabla en la base de datos.""",
    categoria=cat2,
    orden=1
)

Ejercicio.objects.create(
    leccion=leccion3,
    pregunta="¿De qué clase deben heredar todos los modelos en Django?",
    opcion_correcta="models.Model",
    opciones_incorrectas="models.Base, db.Model, Model.Base",
    explicacion="Todos los modelos en Django deben heredar de 'models.Model' para funcionar correctamente con el ORM."
)

print("✅ Datos de ejemplo creados exitosamente!")
print(f"   - {Categoria.objects.count()} categorías")
print(f"   - {Leccion.objects.count()} lecciones")
print(f"   - {Ejercicio.objects.count()} ejercicios")
