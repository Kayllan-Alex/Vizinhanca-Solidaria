from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0008_remove_anuncio_preco_remove_anuncio_requer_deposito_and_more'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Avaliacao',
        ),
    ]
