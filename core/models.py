from django.db import models

class AppSetting(models.Model):
    default_city = models.CharField(max_length=100, default='Ibague')
    latitud_default_city = models.FloatField(default=4.4389)
    longitud_default_city = models.FloatField(default=-75.2322)

    def __str__(self):
        return "Configuración de la Aplicación"

    class Meta:
        verbose_name = "Configuración de la Aplicación"
        verbose_name_plural = "Configuración de la Aplicación"