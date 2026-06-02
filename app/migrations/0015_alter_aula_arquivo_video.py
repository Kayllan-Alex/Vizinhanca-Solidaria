import app.validators
import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0014_delete_solicitacao'),
    ]

    operations = [
        migrations.AlterField(
            model_name='aula',
            name='arquivo_video',
            field=models.FileField(blank=True, null=True, upload_to='aulas/videos/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['mp4', 'mov', 'avi', 'mkv']), app.validators.validar_tamanho_video]),
        ),
    ]
