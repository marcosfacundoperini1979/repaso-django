from django import forms
from .models import Ejercicio


class EjercicioForm(forms.ModelForm):
    """Formulario para crear ejercicios"""
    
    class Meta:
        model = Ejercicio
        fields = ['pregunta', 'opcion_correcta', 'opciones_incorrectas', 'explicacion']
        widgets = {
            'pregunta': forms.Textarea(attrs={'rows': 3}),
            'opciones_incorrectas': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Ejemplo: opcion1, opcion2, opcion3'
            }),
            'explicacion': forms.Textarea(attrs={'rows': 3}),
        }
