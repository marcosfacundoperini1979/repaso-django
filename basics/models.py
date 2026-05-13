from django.db import models
from django.urls import reverse


class Categoria(models.Model):
    """Modelo para las categorías del curso"""
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categorías"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return reverse('categoria_detalle', kwargs={'pk': self.pk})


class Leccion(models.Model):
    """Modelo para las lecciones del curso"""
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='lecciones')
    orden = models.PositiveIntegerField(default=0)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['categoria', 'orden']

    def __str__(self):
        return f"{self.titulo} ({self.categoria.nombre})"

    def get_absolute_url(self):
        return reverse('leccion_detalle', kwargs={'pk': self.pk})


class Ejercicio(models.Model):
    """Modelo para ejercicios interactivos"""
    leccion = models.ForeignKey(Leccion, on_delete=models.CASCADE, related_name='ejercicios')
    pregunta = models.CharField(max_length=300)
    opcion_correcta = models.CharField(max_length=200)
    opciones_incorrectas = models.TextField(help_text="Separadas por comas")
    explicacion = models.TextField(blank=True, help_text="Explicación de la respuesta correcta")

    def __str__(self):
        return f"Ejercicio: {self.pregunta[:50]}..."

    def get_opciones(self):
        """Devuelve todas las opciones mezcladas"""
        import random
        incorrectas = [opt.strip() for opt in self.opciones_incorrectas.split(',')]
        todas = [self.opcion_correcta] + incorrectas
        random.shuffle(todas)
        return todas
