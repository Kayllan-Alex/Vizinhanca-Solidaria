from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0006_perfil_genero_anuncio_campos'),
    ]

    operations = [
        migrations.AddField(
            model_name='anuncio',
            name='extra_campos',
            field=models.JSONField(blank=True, default=dict, null=True),
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='categoria',
            field=models.CharField(choices=[('alimento', 'Alimento'), ('roupa', 'Roupa'), ('ferramenta', 'Ferramenta'), ('livro', 'Livro'), ('eletronico', 'Eletrônico'), ('aula', 'Aula / material educativo'), ('outro', 'Outro')], max_length=20),
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='tipo',
            field=models.CharField(choices=[('doacao', 'Doação'), ('emprestimo', 'Empréstimo')], default='doacao', max_length=20),
        ),
        migrations.AlterField(
            model_name='aula',
            name='arquivo_video',
            field=models.FileField(blank=True, null=True, upload_to='aulas/videos/'),
        ),
        migrations.AlterField(
            model_name='aula',
            name='categoria',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='aula',
            name='conteudo',
            field=models.TextField(blank=True),
        ),
        migrations.AlterField(
            model_name='aula',
            name='descricao',
            field=models.TextField(),
        ),
        migrations.AlterField(
            model_name='aula',
            name='horario',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AlterField(
            model_name='aula',
            name='url_video',
            field=models.URLField(blank=True),
        ),
        migrations.AlterField(
            model_name='denuncia',
            name='objeto_id',
            field=models.PositiveIntegerField(),
        ),
    ]
