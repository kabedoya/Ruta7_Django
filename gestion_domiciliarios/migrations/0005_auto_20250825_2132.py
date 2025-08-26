from django.db import migrations, models
import datetime
import django.utils.timezone


class Migration(migrations.Migration):

    dependencies = [
        ('gestion_domiciliarios', '0004_auto_20250825_2120'),
    ]

    operations = [
        migrations.AddField(
            model_name='domiciliario',
            name='telefono',
            field=models.CharField(default='', max_length=20),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='email',
            field=models.EmailField(default='example@example.com'),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='direccion',
            field=models.CharField(default='', max_length=255),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='ciudad',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='codigo_postal',
            field=models.CharField(default='', max_length=10),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='pais',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='fecha_nacimiento',
            field=models.DateField(default=datetime.date(2000, 1, 1)),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='fecha_registro',
            field=models.DateTimeField(auto_now_add=True, default=django.utils.timezone.now),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='fecha_actualizacion',
            field=models.DateTimeField(auto_now=True, default=django.utils.timezone.now),
            preserve_default=False,
        ),
    ]