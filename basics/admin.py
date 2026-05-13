from django.contrib import admin
from .models import Categoria, Leccion, Ejercicio


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'creado_en']
    search_fields = ['nombre', 'descripcion']
    ordering = ['nombre']


@admin.register(Leccion)
class LeccionAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'categoria', 'orden', 'actualizado_en']
    list_filter = ['categoria']
    search_fields = ['titulo', 'contenido']
    ordering = ['categoria', 'orden']


@admin.register(Ejercicio)
class EjercicioAdmin(admin.ModelAdmin):
    list_display = ['pregunta', 'leccion', 'opcion_correcta']
    list_filter = ['leccion__categoria']
    search_fields = ['pregunta', 'opcion_correcta']
