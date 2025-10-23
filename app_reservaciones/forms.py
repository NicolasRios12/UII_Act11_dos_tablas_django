from django import forms
from .models import clientes

class clientesForm(forms.ModelForm):
    class Meta:
        model = clientes
        fields = ['nombre_cliente', 'telefono', 'email' , 'fecha_registro', 'foto_cliente']