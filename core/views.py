from django.shortcuts import render, redirect
from django.urls import reverse

def index(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect(reverse('clientes:dashboard'))
        else:
            return redirect(reverse('gestion_pedidos:mis_pedidos'))
    return render(request, 'index.html')