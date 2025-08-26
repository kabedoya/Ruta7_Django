from django.db import models
from gestion_domiciliarios.models import Domiciliario
from gestion_clientes.models import Cliente

class Pedido(models.Model):
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('asignado', 'Asignado'),
        ('en_camino', 'En Camino'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
        ('rechazado', 'Rechazado')
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos', null=True)
    descripcion = models.TextField(blank=True, default='')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    direccion_recogida = models.CharField(max_length=255)
    latitud_recogida = models.FloatField(default=0.0)
    longitud_recogida = models.FloatField(default=0.0)
    direccion_entrega = models.CharField(max_length=255, blank=True, null=True)
    latitud_entrega = models.FloatField(blank=True, null=True)
    longitud_entrega = models.FloatField(blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    domiciliario_asignado = models.ForeignKey(Domiciliario, on_delete=models.SET_NULL, null=True, blank=True, related_name='pedidos')

    def __str__(self):
        return f"Pedido {self.id} - {self.estado}"