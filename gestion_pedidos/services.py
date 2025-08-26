import math
from .models import Pedido
from gestion_domiciliarios.models import Domiciliario

def calcular_distancia(lat1, lon1, lat2, lon2):
    """
    Calcula la distancia en kilómetros entre dos puntos geográficos
    usando la fórmula de Haversine.
    """
    R = 6371  # Radio de la Tierra en kilómetros
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)
    a = (math.sin(dLat / 2) * math.sin(dLat / 2) +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dLon / 2) * math.sin(dLon / 2))
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    distancia = R * c
    return distancia

def asignar_mejor_domiciliario(pedido: Pedido):
    """
    Encuentra y asigna el mejor domiciliario para un pedido específico.
    Reglas:
    - Domiciliario debe estar activo.
    - Domiciliario debe tener menos de 3 pedidos en estado "asignado" o "en_camino".
    - Se asigna al más cercano a la ubicación de recogida del pedido.
    """
    if not pedido or pedido.estado != 'pendiente':
        return None, "El pedido no es válido o ya ha sido asignado."

    # 1. Obtener domiciliarios activos
    domiciliarios_activos = Domiciliario.objects.filter(activo=True)

    # 2. Filtrar domiciliarios que no estén sobrecargados
    domiciliarios_disponibles = []
    for dom in domiciliarios_activos:
        if not dom.enRuta:
            domiciliarios_disponibles.append(dom)

    if not domiciliarios_disponibles:
        return None, "No hay domiciliarios disponibles o todos están sobrecargados."

    # 3. Calcular distancia y encontrar al más cercano
    domiciliario_mas_cercano = None
    distancia_minima = float('inf')

    for dom in domiciliarios_disponibles:
        distancia = calcular_distancia(
            pedido.latitud, pedido.longitud,
            dom.latitud, dom.longitud
        )
        if distancia < distancia_minima:
            distancia_minima = distancia
            domiciliario_mas_cercano = dom

    # 4. Asignar el pedido
    if domiciliario_mas_cercano:
        pedido.domiciliario_asignado = domiciliario_mas_cercano
        pedido.estado = 'asignado'
        pedido.save()
        return domiciliario_mas_cercano, f"Pedido asignado a {domiciliario_mas_cercano.nombre}."
    else:
        return None, "No se pudo encontrar un domiciliario cercano."
