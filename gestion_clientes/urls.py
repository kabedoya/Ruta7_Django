from django.urls import path
from . import views

app_name = 'gestion_clientes'

urlpatterns = [
    path('registro/', views.registro_view, name='registro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('pedidos/<int:pedido_id>/', views.pedido_detalle_view, name='pedido_detalle'),
    path('pedidos/nuevo/', views.crear_pedido_view, name='crear_pedido'),
]
