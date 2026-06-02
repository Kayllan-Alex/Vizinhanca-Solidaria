import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0007_anuncio_extra_campos_alter_anuncio_categoria_and_more'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='anuncio',
            name='preco',
        ),
        migrations.RemoveField(
            model_name='anuncio',
            name='requer_deposito',
        ),
        migrations.RemoveField(
            model_name='anuncio',
            name='telefone_contato',
        ),
        migrations.RemoveField(
            model_name='anuncio',
            name='valor_deposito',
        ),
        migrations.RemoveField(
            model_name='aula',
            name='professor',
        ),
        migrations.RemoveField(
            model_name='perfil',
            name='avaliacao',
        ),
        migrations.RemoveField(
            model_name='perfil',
            name='total_anuncios',
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='arquivo_material',
            field=models.FileField(blank=True, null=True, upload_to='anuncios/materiais/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx', 'ppt', 'pptx', 'zip'])]),
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='dias_emprestimo',
            field=models.PositiveIntegerField(blank=True, null=True),
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='extra_campos',
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='foto',
            field=models.ImageField(blank=True, null=True, upload_to='anuncios/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])]),
        ),
        migrations.AlterField(
            model_name='aula',
            name='arquivo_video',
            field=models.FileField(blank=True, null=True, upload_to='aulas/videos/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['mp4', 'mov', 'avi', 'mkv'])]),
        ),
        migrations.AlterField(
            model_name='aula',
            name='foto',
            field=models.ImageField(blank=True, null=True, upload_to='aulas/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])]),
        ),
        migrations.AlterField(
            model_name='perfil',
            name='foto_perfil',
            field=models.ImageField(blank=True, null=True, upload_to='perfis/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])]),
        ),
    ]
