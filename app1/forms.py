from django import forms
from django.core.exceptions import ValidationError
from datetime import date
from .models import TipoMascota, Mascota, Persona, PostMascota

class TipoMascotaForm(forms.ModelForm):
    class Meta:
        model = TipoMascota
        fields = ['nombre', 'descripcion']

        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. Perro'
            }),
            'descripcion': forms.Textarea(attrs={
                'class':'form-control',
                'placeholder':'Ej. Mascotas caninas de todas las razas',
                'rows':3
            }) 
        }

        labels = {
            'nombre':'Nombre del tipo',
            'descripcion': 'Descripcion'
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if not nombre or nombre.strip() == '':
            raise forms.ValidationError("El nombre no puede estar vacio")
        if TipoMascota.objects.filter(nombre__iexact=nombre.strip()).exists():
            raise forms.ValidationError("Este tipo de mascota ya existe")
        return nombre.strip()
    
    def clean(self):
        cleaned = super().clean()
        nombre = cleaned.get('nombre')
        descripcion = cleaned.get('descripcion')
        if nombre and descripcion and nombre.strip().lower() == descripcion.strip().lower():
            raise forms.ValidationError("El nombre y la descripcion no pueden ser iguales")
        return cleaned
    
    
    
    
    """
        =========================================================
         SECCIÓN: CREAR EL FORMULARIO PostMascotaForm
         ---------------------------------------------------------
         TODO: Crear el formulario con los campos indicados
        =========================================================
    """
    class PostMascotaForm(forms.ModelForm):

        class Meta:
            model = PostMascota
            fields = ['titulo', 'descripcion', 'fecha', 'foto']
            
            widgets = {
                'titulo': forms.TextInput(attrs={
                    'class': 'form-control',
                    'placeholder': 'Ingrese un título descriptivo'
                }),
                'descripcion': forms.Textarea(attrs={
                    'class': 'form-control',
                    'placeholder': 'Ingrese una descripción detallada (mínimo 20 caracteres)',
                    'rows': 3
                }),
                'fecha': forms.DateInput(attrs={
                    'class': 'form-control',
                    'type': 'date'
                }),
                'foto': forms.ClearableFileInput(attrs={
                    'class': 'form-control'
                })
            }

            labels = {
                'titulo ': 'Título del post',
                'descripcion ': 'Descripción',
                'fecha ': 'Fecha de publicación',
                'foto ': 'Foto',
            }

    # =========================================================
    # VALIDACIÓN
    # =========================================================

    def clean_descripcion(self):
        descripcion = self.cleaned_data.get('descripcion')
        if descripcion and len(descripcion) < 20:
            raise ValidationError("La descripción debe tener al menos 20 caracteres.")
        return descripcion

    def clean_fecha(self):
        fecha_ingresada = self.cleaned_data.get('fecha')
        if fecha_ingresada and fecha_ingresada > date.today():
            raise ValidationError("La fecha no puede ser mayor a la fecha actual.")
        return fecha_ingresada