from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0013_denuncia_denunciado_delete_solicitacao'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Solicitacao',
        ),
    ]
