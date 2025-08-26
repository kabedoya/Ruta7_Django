from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('gestion_domiciliarios', '0003_auto_20250825_2119'),
    ]

    operations = [
        migrations.AddField(
            model_name='domiciliario',
            name='cedula',
            field=models.CharField(default='', max_length=20),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='domiciliario',
            name='enRuta',
            field=models.BooleanField(default=True),
            preserve_default=False,
        ),
    ]