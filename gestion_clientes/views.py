from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import ClienteRegistrationForm
from gestion_pedidos.models import Pedido
from gestion_pedidos.forms import PedidoForm # Import PedidoForm
from .models import Cliente # Import the Cliente model
import json

def registro_view(request):
    if request.method == 'POST':
        form = ClienteRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/') # Redirigir a la pÃ¡gina principal despuÃ©s del registro
    else:
        form = ClienteRegistrationForm()
    return render(request, 'gestion_clientes/registro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('/') # Redirigir a la pÃ¡gina principal despuÃ©s del login
    else:
        form = AuthenticationForm()
    return render(request, 'gestion_clientes/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('/') # Redirigir a la pÃ¡gina principal despuÃ©s del logout

@login_required
def dashboard_view(request):
    # Obtener el objeto Cliente asociado al usuario logueado
    # Esto asume que cada User tiene un Cliente asociado (OneToOneField)
    try:
        cliente = request.user.cliente
    except Cliente.DoesNotExist:
        # Manejar el caso donde un User no tiene un Cliente asociado
        # Esto podrÃ­a pasar si se crearon usuarios directamente en el admin
        # sin pasar por el formulario de registro de clientes.
        # PodrÃ­amos redirigir a una pÃ¡gina de error o crear el perfil Cliente aquÃ­.
        # Por ahora, simplemente pasaremos una lista vacÃ­a de pedidos.
        pedidos = []
    else:
        pedidos = Pedido.objects.filter(cliente=cliente).order_by('-id')

    return render(request, 'gestion_clientes/dashboard.html', {'pedidos': pedidos})

@login_required
def pedido_detalle_view(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, cliente__user=request.user)

    domiciliario_data = None
    if pedido.domiciliario_asignado and pedido.estado == 'en_camino':
        domiciliario_data = {
            "lat": pedido.domiciliario_asignado.latitud,
            "lon": pedido.domiciliario_asignado.longitud,
            "nombre": pedido.domiciliario_asignado.nombre
        }

    context = {
        "pedido": pedido,
        "domiciliario_json": json.dumps(domiciliario_data) if domiciliario_data else 'null'
    }
    return render(request, 'gestion_clientes/pedido_detalle.html', context)

@login_required
def crear_pedido_view(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.cliente = request.user.cliente # Asignar el cliente logueado
            pedido.save()
            return redirect('clientes:dashboard') # Redirigir al dashboard
    else:
        form = PedidoForm()
    return render(request, 'gestion_clientes/crear_pedido.html', {'form': form})
