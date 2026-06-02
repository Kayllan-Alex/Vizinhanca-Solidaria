import app.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0009_delete_avaliacao'),
    ]

    operations = [
        migrations.AddField(
            model_name='anuncio',
            name='telefone_contato',
            field=models.CharField(blank=True, help_text='Formato: (XX) 9XXXX-XXXX', max_length=20, validators=[app.validators.validar_telefone]),
        ),
        migrations.AlterField(
            model_name='aula',
            name='telefone',
            field=models.CharField(blank=True, help_text='Formato: (XX) 9XXXX-XXXX', max_length=20, validators=[app.validators.validar_telefone]),
        ),
        migrations.AlterField(
            model_name='perfil',
            name='telefone',
            field=models.CharField(blank=True, help_text='Formato: (XX) 9XXXX-XXXX', max_length=20, validators=[app.validators.validar_telefone]),
        ),
    ]
