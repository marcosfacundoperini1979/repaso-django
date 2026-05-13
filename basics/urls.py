from django.urls import path
from .views import (
    HomeView,
    CategoriaListView,
    CategoriaDetailView,
    LeccionListView,
    LeccionDetailView,
    EjercicioCreateView,
    verificar_ejercicio,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('categorias/', CategoriaListView.as_view(), name='categoria_lista'),
    path('categorias/<int:pk>/', CategoriaDetailView.as_view(), name='categoria_detalle'),
    path('lecciones/', LeccionListView.as_view(), name='leccion_lista'),
    path('lecciones/<int:pk>/', LeccionDetailView.as_view(), name='leccion_detalle'),
    path('lecciones/<int:leccion_pk>/ejercicios/nuevo/', EjercicioCreateView.as_view(), name='ejercicio_nuevo'),
    path('ejercicios/<int:pk>/verificar/', verificar_ejercicio, name='verificar_ejercicio'),
]
