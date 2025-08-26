from django.urls import path
from .views import asignar_pedido_view, mapa_view, mapa_pedido_detalle_view, mis_pedidos_view, crear_pedido_view

app_name = 'gestion_pedidos'

urlpatterns = [
    path('pedidos/<int:pedido_id>/asignar/', asignar_pedido_view, name='asignar_pedido'),
    path('mapa/', mapa_view, name='mapa_pedidos'),
    path('mapa/pedido/<int:pedido_id>/', mapa_pedido_detalle_view, name='mapa_pedido_detalle'),
    path('mis_pedidos/', mis_pedidos_view, name='mis_pedidos'),
    path('nuevo_pedido/', crear_pedido_view, name='crear_pedido'),
]
