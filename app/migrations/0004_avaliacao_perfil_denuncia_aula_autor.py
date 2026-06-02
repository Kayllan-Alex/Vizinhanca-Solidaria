import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0003_aula'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name='aula',
            name='autor',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='aulas_publicadas', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='aula',
            name='conteudo',
            field=models.TextField(blank=True, help_text='Conteúdo completo da aula (texto, roteiro, materiais)'),
        ),
        migrations.AddField(
            model_name='aula',
            name='url_video',
            field=models.URLField(blank=True, help_text='Link para vídeo (ex.: YouTube)'),
        ),
        migrations.AlterField(
            model_name='aula',
            name='descricao',
            field=models.TextField(help_text='Resumo curto para listagens'),
        ),
        migrations.AlterField(
            model_name='aula',
            name='email',
            field=models.EmailField(blank=True, max_length=254),
        ),
        migrations.AlterField(
            model_name='aula',
            name='horario',
            field=models.CharField(blank=True, default='', help_text='Ex: Terça e Quinta, 18:30-20:00', max_length=100),
        ),
        migrations.AlterField(
            model_name='aula',
            name='localizacao',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        migrations.AlterField(
            model_name='aula',
            name='professor',
            field=models.CharField(blank=True, max_length=150),
        ),
        migrations.AlterField(
            model_name='aula',
            name='telefone',
            field=models.CharField(blank=True, max_length=20),
        ),
        migrations.CreateModel(
            name='AvaliacaoPerfil',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nota', models.IntegerField(choices=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)])),
                ('comentario', models.TextField()),
                ('criado_em', models.DateTimeField(auto_now_add=True)),
                ('atualizado_em', models.DateTimeField(auto_now=True)),
                ('avaliado', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='avaliacoes_perfil_recebidas', to=settings.AUTH_USER_MODEL)),
                ('avaliador', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='avaliacoes_perfil_feitas', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-criado_em'],
                'constraints': [models.UniqueConstraint(fields=('avaliador', 'avaliado'), name='unique_avaliacao_perfil_par')],
            },
        ),
        migrations.CreateModel(
            name='Denuncia',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('tipo', models.CharField(choices=[('perfil', 'Perfil'), ('anuncio', 'Anúncio'), ('aula', 'Aula')], max_length=20)),
                ('objeto_id', models.PositiveIntegerField(help_text='ID do usuário (perfil), anúncio ou aula conforme o tipo')),
                ('motivo', models.CharField(choices=[('spam', 'Spam ou propaganda'), ('ofensa', 'Ofensas ou assédio'), ('enganoso', 'Conteúdo enganoso ou ilegal'), ('outro', 'Outro')], max_length=20)),
                ('descricao', models.TextField()),
                ('criado_em', models.DateTimeField(auto_now_add=True)),
                ('denunciante', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='denuncias_feitas', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-criado_em'],
                'indexes': [models.Index(fields=['denunciante', 'tipo', 'objeto_id', 'criado_em'], name='app_denunci_denunci_11e5fd_idx')],
            },
        ),
    ]
