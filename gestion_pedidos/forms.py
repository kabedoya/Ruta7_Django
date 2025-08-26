from django import forms
from .models import Pedido

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['descripcion', 'direccion_recogida', 'direccion_entrega', 'latitud_recogida', 'longitud_recogida', 'latitud_entrega', 'longitud_entrega']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'latitud_recogida': forms.NumberInput(attrs={'step': "0.000001"}),
            'longitud_recogida': forms.NumberInput(attrs={'step': "0.000001"}),
            'latitud_entrega': forms.NumberInput(attrs={'step': "0.000001"}),
            'longitud_entrega': forms.NumberInput(attrs={'step': "0.000001"}),
        }
