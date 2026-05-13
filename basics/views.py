from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Categoria, Leccion, Ejercicio
from .forms import EjercicioForm


class HomeView(ListView):
    """Vista para la página de inicio"""
    model = Categoria
    template_name = 'basics/home.html'
    context_object_name = 'categorias'


class CategoriaListView(ListView):
    """Lista todas las categorías"""
    model = Categoria
    template_name = 'basics/categoria_list.html'
    context_object_name = 'categorias'


class CategoriaDetailView(DetailView):
    """Muestra los detalles de una categoría con sus lecciones"""
    model = Categoria
    template_name = 'basics/categoria_detail.html'
    context_object_name = 'categoria'


class LeccionListView(ListView):
    """Lista todas las lecciones"""
    model = Leccion
    template_name = 'basics/leccion_list.html'
    context_object_name = 'lecciones'


class LeccionDetailView(DetailView):
    """Muestra los detalles de una lección con sus ejercicios"""
    model = Leccion
    template_name = 'basics/leccion_detail.html'
    context_object_name = 'leccion'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['ejercicios'] = self.object.ejercicios.all()
        return context


class EjercicioCreateView(CreateView):
    """Crea un nuevo ejercicio"""
    model = Ejercicio
    form_class = EjercicioForm
    template_name = 'basics/ejercicio_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        leccion = get_object_or_404(Leccion, pk=self.kwargs['leccion_pk'])
        form.instance.leccion = leccion
        return super().form_valid(form)


def verificar_ejercicio(request, pk):
    """Verifica la respuesta de un ejercicio"""
    ejercicio = get_object_or_404(Ejercicio, pk=pk)
    if request.method == 'POST':
        respuesta = request.POST.get('respuesta', '')
        correcto = respuesta == ejercicio.opcion_correcta
        return render(request, 'basics/resultado.html', {
            'ejercicio': ejercicio,
            'respuesta': respuesta,
            'correcto': correcto
        })
    return redirect('leccion_detalle', pk=ejercicio.leccion.pk)
