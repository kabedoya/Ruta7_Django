from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from .models import Pedido
from gestion_domiciliarios.models import Domiciliario
from .services import asignar_mejor_domiciliario
import json

def asignar_pedido_view(request, pedido_id):
    """
    Vista para disparar la asignación de un domiciliario a un pedido.
    """
    # Obtenemos el pedido, si no existe, devuelve un error 404
    pedido = get_object_or_404(Pedido, id=pedido_id)

    # Llamamos a nuestro servicio de asignación
    domiciliario, mensaje = asignar_mejor_domiciliario(pedido)

    if domiciliario:
        from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from .models import Pedido
from gestion_domiciliarios.models import Domiciliario
from .services import asignar_mejor_domiciliario
import json

def asignar_pedido_view(request, pedido_id):
    """
    Vista para disparar la asignación de un domiciliario a un pedido.
    """
    # Obtenemos el pedido, si no existe, devuelve un error 404
    pedido = get_object_or_404(Pedido, id=pedido_id)

    # Llamamos a nuestro servicio de asignación
    domiciliario, mensaje = asignar_mejor_domiciliario(pedido)

    if domiciliario:
        return JsonResponse({'status': 'success', 'message': mensaje, 'domiciliario_id': domiciliario.id})
    else:
        return JsonResponse({'status': 'error', 'message': mensaje}, status=400)

def mapa_view(request):
    """
    Vista para mostrar el mapa con la ubicación de pedidos y domiciliarios.
    """
    # Filtramos por pedidos que no han sido entregados o cancelados
    pedidos = Pedido.objects.exclude(estado__in=['entregado', 'cancelado'])
    # Obtenemos todos los domiciliarios activos
    domiciliarios = Domiciliario.objects.filter(activo=True)

    # Convertimos los datos a un formato que se pueda usar en JavaScript
    pedidos_data = [{
        "id": p.id,
        "lat": p.latitud_entrega,
        "lon": p.longitud_entrega,
        "descripcion": p.descripcion,
        "estado": p.get_estado_display()
    } for p in pedidos]

    domiciliarios_data = [{
        "id": d.id,
        "lat": d.latitud,
        "lon": d.longitud,
        "nombre": d.nombre
    } for d in domiciliarios]

    context = {
        "pedidos_json": json.dumps(pedidos_data),
        "domiciliarios_json": json.dumps(domiciliarios_data)
    }

    return render(request, 'gestion_pedidos/mapa.html', context)

def mapa_pedido_detalle_view(request, pedido_id):
    """
    Vista para mostrar el mapa con la ubicación de un pedido específico.
    """
    pedido = get_object_or_404(Pedido, id=pedido_id)

    pedidos_data = [{
        "id": pedido.id,
        "lat": pedido.latitud_entrega,
        "lon": pedido.longitud_entrega,
        "descripcion": pedido.descripcion,
        "estado": pedido.get_estado_display()
    }]

    context = {
        "pedidos_json": json.dumps(pedidos_data),
        "domiciliarios_json": "[]" # No mostrar domiciliarios en esta vista
    }

    return render(request, 'gestion_pedidos/mapa.html', context)

def mis_pedidos_view(request):
    """
    Vista para mostrar los pedidos del cliente logueado.
    """
    if request.user.is_authenticated:
        pedidos = Pedido.objects.filter(cliente=request.user.cliente).order_by('-id')
        
        pedidos_data = [{
            "id": p.id,
            "lat": p.latitud_entrega,
            "lon": p.longitud_entrega,
            "descripcion": p.descripcion,
            "estado": p.get_estado_display()
        } for p in pedidos if p.latitud_entrega and p.longitud_entrega]

        context = {
            'pedidos': pedidos,
            'pedidos_json': json.dumps(pedidos_data)
        }
        return render(request, 'gestion_pedidos/mis_pedidos.html', context)
    else:
        # Redirect to login or show an error
        return redirect('gestion_clientes:login') # Assuming a login URL name

def crear_pedido_view(request):
    """
    Vista para crear un nuevo pedido.
    """
    from gestion_pedidos.forms import PedidoForm # Import here to avoid circular dependency if not needed elsewhere
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            # Asignar el cliente asociado al usuario logueado
            pedido.cliente = request.user.cliente
            pedido.save()
            return redirect('gestion_pedidos:mis_pedidos') # Redirect to mis_pedidos after creation
    else:
        form = PedidoForm()
    return render(request, 'gestion_pedidos/crear_pedido.html', {'form': form})
