from django.contrib import admin, messages
from django.urls import path
from django.shortcuts import render
from django.utils.html import format_html
from django.urls import reverse
from .models import Pedido
from gestion_domiciliarios.models import Domiciliario
from .services import asignar_mejor_domiciliario # Import the service function
import json

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'descripcion', 'direccion_recogida', 'direccion_entrega', 'latitud_recogida', 'longitud_recogida', 'latitud_entrega', 'longitud_entrega', 'estado', 'domiciliario_asignado', 'asignar_domiciliario_column') # Add custom column to list_display
    list_filter = ('estado', 'domiciliario_asignado')
    search_fields = ('descripcion', 'direccion_recogida', 'direccion_entrega', 'cliente__user__username', 'domiciliario_asignado__nombre')
    raw_id_fields = ('cliente', 'domiciliario_asignado')
    ordering = ('id',)
    actions = ['assign_domiciliario_action'] # Register the custom action

    fieldsets = (
        (None, {
            'fields': ('cliente', 'descripcion', 'estado', 'domiciliario_asignado')
        }),
        ('Detalles de Ubicación', {
            'fields': ('direccion_recogida', 'latitud_recogida', 'longitud_recogida', 'direccion_entrega', 'latitud_entrega', 'longitud_entrega'),
            'classes': ('collapse',)
        }),
    )

    @admin.action(description="Asignar domiciliario al pedido seleccionado")
    def assign_domiciliario_action(self, request, queryset):
        assigned_count = 0
        for pedido in queryset:
            if pedido.estado == 'pendiente': # Only assign if the order is pending
                domiciliario, message = asignar_mejor_domiciliario(pedido)
                if domiciliario:
                    assigned_count += 1
                    self.message_user(request, f"Pedido {pedido.id} asignado a {domiciliario.nombre}.", messages.SUCCESS)
                else:
                    self.message_user(request, f"No se pudo asignar domiciliario para el Pedido {pedido.id}: {message}", messages.WARNING)
            else:
                self.message_user(request, f"Pedido {pedido.id} no está pendiente y no puede ser asignado.", messages.INFO)
        
        if assigned_count > 0:
            self.message_user(request, f"Se asignaron {assigned_count} domiciliarios exitosamente.", messages.SUCCESS)

    @admin.display(description="Asignar")
    def asignar_domiciliario_column(self, obj):
        if obj.estado == 'pendiente':
            return format_html(
                '<a class="button" href="{}">Asignar</a>',
                reverse('admin:%s_%s_assign_domiciliario_view' % (self.opts.app_label, self.opts.model_name), args=[obj.pk])
            )
        return "-"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('mapa/', self.admin_site.admin_view(self.mapa_view), name='mapa_pedidos_admin'),
            path('<int:object_id>/assign_domiciliario_view/', self.admin_site.admin_view(self.assign_domiciliario_single_view), name='%s_%s_assign_domiciliario_view' % (self.opts.app_label, self.opts.model_name)),
        ]
        return custom_urls + urls

    def assign_domiciliario_single_view(self, request, object_id, extra_context=None):
        pedido = self.get_object(request, object_id)
        if pedido:
            domiciliario, message = asignar_mejor_domiciliario(pedido)
            if domiciliario:
                self.message_user(request, f"Pedido {pedido.id} asignado a {domiciliario.nombre}.", messages.SUCCESS)
            else:
                self.message_user(request, f"No se pudo asignar domiciliario para el Pedido {pedido.id}: {message}", messages.WARNING)
        return self.changelist_view(request, extra_context)

    def changelist_view(self, request, extra_context=None):
        # Llama a la vista de lista de cambios original
        response = super().changelist_view(request, extra_context)
        
        # Si la respuesta no es un TemplateResponse, no podemos agregar contexto.
        if not hasattr(response, 'context_data'):
            return response

        # Obtener el queryset filtrado de la lista de cambios
        cl = response.context_data['cl']
        filtered_pedidos_qs = cl.queryset

        # Preparar datos de pedidos para el mapa
        pedidos_data = [{
            "id": p.id, "lat": p.latitud_recogida, "lon": p.longitud_recogida,
            "descripcion": p.descripcion, "estado": p.get_estado_display()
        } for p in filtered_pedidos_qs if p.latitud_recogida is not None and p.longitud_recogida is not None]

        # Determinar qué domiciliarios mostrar
        domiciliario_filter_id = request.GET.get('domiciliario_asignado__id__exact')
        
        if domiciliario_filter_id:
            # Si se filtra por un domiciliario específico, mostrar solo ese
            domiciliarios_qs = Domiciliario.objects.filter(id=domiciliario_filter_id, activo=True)
        elif cl.get_query_string():
            # Si hay otros filtros activos, mostrar domiciliarios de los pedidos filtrados
            domiciliario_ids = filtered_pedidos_qs.values_list('domiciliario_asignado_id', flat=True).distinct()
            domiciliarios_qs = Domiciliario.objects.filter(id__in=[did for did in domiciliario_ids if did is not None])
        else:
            # Si no hay filtros, mostrar todos los domiciliarios activos
            domiciliarios_qs = Domiciliario.objects.filter(activo=True)

        domiciliarios_data = [{
            "id": d.id, "lat": d.latitud, "lon": d.longitud,
            "nombre": d.nombre
        } for d in domiciliarios_qs if d.latitud is not None and d.longitud is not None]

        # Agrega los datos al contexto
        response.context_data['pedidos_json'] = json.dumps(pedidos_data)
        response.context_data['domiciliarios_json'] = json.dumps(domiciliarios_data)
        
        return response

    def mapa_view(self, request):
        # Esta vista ahora está integrada, pero la dejamos por si se necesita acceso directo
        pedidos = Pedido.objects.exclude(estado__in=['entregado', 'cancelado'])
        domiciliarios = Domiciliario.objects.filter(activo=True)

        pedidos_data = [{"id": p.id, "lat": p.latitud_recogida, "lon": p.longitud_recogida, "descripcion": p.descripcion, "estado": p.get_estado_display()} for p in pedidos]
        domiciliarios_data = [{"id": d.id, "lat": d.latitud, "lon": d.longitud, "nombre": d.nombre} for d in domiciliarios]

        context = {
            'pedidos_json': json.dumps(pedidos_data),
            'domiciliarios_json': json.dumps(domiciliarios_data),
            'title': 'Mapa de Pedidos y Domiciliarios'
        }
        return render(request, 'admin/gestion_pedidos/pedido/mapa_admin.html', context)

    class Media:
        css = {
            'all': ('https://unpkg.com/leaflet@1.7.1/dist/leaflet.css', 'css/admin_custom.css')
        }
        js = ('https://unpkg.com/leaflet@1.7.1/dist/leaflet.js', 'gestion_pedidos/js/admin_map.js',)
