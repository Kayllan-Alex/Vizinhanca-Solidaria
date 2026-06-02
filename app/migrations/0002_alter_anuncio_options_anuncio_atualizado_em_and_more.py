import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='anuncio',
            options={'ordering': ['-criado_em']},
        ),
        migrations.AddField(
            model_name='anuncio',
            name='atualizado_em',
            field=models.DateTimeField(auto_now=True),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='data_validade',
            field=models.DateField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='dias_emprestimo',
            field=models.IntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='foto',
            field=models.ImageField(blank=True, null=True, upload_to='anuncios/'),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='localizacao',
            field=models.CharField(default='N/A', max_length=255),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='marca_alimento',
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='preco',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='requer_deposito',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='telefone_contato',
            field=models.CharField(blank=True, max_length=20),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='tipo',
            field=models.CharField(choices=[('doacao', 'Doação'), ('emprestimo', 'Empréstimo'), ('venda', 'Venda')], default='doacao', max_length=20),
        ),
        migrations.AddField(
            model_name='anuncio',
            name='valor_deposito',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
        ),
        migrations.AddField(
            model_name='perfil',
            name='avaliacao',
            field=models.FloatField(default=5.0),
        ),
        migrations.AddField(
            model_name='perfil',
            name='foto_perfil',
            field=models.ImageField(blank=True, null=True, upload_to='perfis/'),
        ),
        migrations.AddField(
            model_name='perfil',
            name='total_anuncios',
            field=models.IntegerField(default=0),
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='categoria',
            field=models.CharField(choices=[('alimento', 'Alimento'), ('roupa', 'Roupa'), ('ferramenta', 'Ferramenta'), ('livro', 'Livro'), ('eletronico', 'Eletrônico'), ('movel', 'Móvel'), ('servico', 'Serviço'), ('outro', 'Outro')], max_length=20),
        ),
        migrations.AlterField(
            model_name='anuncio',
            name='usuario',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='anuncios', to=settings.AUTH_USER_MODEL),
        ),
        migrations.CreateModel(
            name='Solicitacao',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('mensagem', models.TextField()),
                ('status', models.CharField(choices=[('pendente', 'Pendente'), ('aceito', 'Aceito'), ('rejeitado', 'Rejeitado'), ('concluido', 'Concluído')], default='pendente', max_length=20)),
                ('criado_em', models.DateTimeField(auto_now_add=True)),
                ('respondido_em', models.DateTimeField(blank=True, null=True)),
                ('anuncio', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='solicitacoes', to='app.anuncio')),
                ('usuario_solicitante', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='solicitacoes_feitas', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-criado_em'],
            },
        ),
        migrations.CreateModel(
            name='Avaliacao',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('estrelas', models.IntegerField(choices=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)])),
                ('comentario', models.TextField(blank=True)),
                ('criado_em', models.DateTimeField(auto_now_add=True)),
                ('anuncio', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='app.anuncio')),
                ('usuario_avaliado', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='avaliacoes_recebidas', to=settings.AUTH_USER_MODEL)),
                ('usuario_avaliador', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='avaliacoes_feitas', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'unique_together': {('usuario_avaliado', 'usuario_avaliador', 'anuncio')},
            },
        ),
    ]
