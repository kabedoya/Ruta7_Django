from django.contrib import admin
from .models import Domiciliario
import json

@admin.register(Domiciliario)
class DomiciliarioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'activo', 'latitud', 'longitud')
    list_filter = ('activo',)
    search_fields = ('nombre',)
    changelist_template = 'admin/gestion_domiciliarios/domiciliario/change_list.html'

    change_form_template = 'admin/gestion_domiciliarios/domiciliario/change_form.html'

    fieldsets = (
        (None, {
            'fields': ('nombre', 'activo')
        }),
        ('Ubicación', {
            'fields': ('latitud', 'longitud'),
        }),
    )

    def changelist_view(self, request, extra_context=None):
        response = super().changelist_view(request, extra_context)

        if not hasattr(response, 'context_data'):
            return response

        cl = response.context_data['cl']
        filtered_qs = cl.queryset

        domiciliarios_data = [{
            "id": d.id,
            "lat": d.latitud,
            "lon": d.longitud,
            "nombre": d.nombre
        } for d in filtered_qs if d.latitud is not None and d.longitud is not None]

        response.context_data['domiciliarios_json'] = json.dumps(domiciliarios_data)
        
        return response