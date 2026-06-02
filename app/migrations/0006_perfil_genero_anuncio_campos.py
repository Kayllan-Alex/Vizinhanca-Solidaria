from django.db import migrations, models


def limpar_categoria_servico(apps, schema_editor):
    Anuncio = apps.get_model('app', 'Anuncio')
    Anuncio.objects.filter(categoria='servico').update(categoria='outro')


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0005_perfil_chave_aula_video_likes'),
    ]

    operations = [
        migrations.AddField(
            model_name='anuncio',
            name='arquivo_material',
            field=models.FileField(blank=True, null=True, upload_to='anuncios/materiais/'),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='tamanho_roupa',
            field=models.CharField(blank=True, max_length=40),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='tecido_roupa',
            field=models.CharField(blank=True, max_length=120),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='url_material',
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name='perfil',
            name='genero',
            field=models.CharField(blank=True, choices=[('M', 'Homem'), ('F', 'Mulher')], max_length=1, null=True),
        ),
        migrations.RunPython(limpar_categoria_servico, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='anuncio',
            name='categoria',
            field=models.CharField(choices=[('alimento', 'Alimento'), ('roupa', 'Roupa'), ('ferramenta', 'Ferramenta'), ('livro', 'Livro'), ('eletronico', 'Eletrônico'), ('movel', 'Móvel'), ('aula', 'Aula / material educativo'), ('outro', 'Outro')], max_length=20),
        ),
    ]
