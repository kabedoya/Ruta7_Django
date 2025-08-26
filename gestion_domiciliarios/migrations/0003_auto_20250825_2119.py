from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('gestion_domiciliarios', '0002_remove_domiciliario_pedidos_asignados'),
    ]

    operations = [
        migrations.AddField(
            model_name='domiciliario',
            name='apellido',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
    ]