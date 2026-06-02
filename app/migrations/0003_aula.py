from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0002_alter_anuncio_options_anuncio_atualizado_em_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='Aula',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('titulo', models.CharField(max_length=200)),
                ('descricao', models.TextField()),
                ('professor', models.CharField(max_length=150)),
                ('email', models.EmailField(max_length=254)),
                ('telefone', models.CharField(max_length=20)),
                ('localizacao', models.CharField(max_length=255)),
                ('horario', models.CharField(help_text='Ex: Terça e Quinta, 18:30-20:00', max_length=100)),
                ('categoria', models.CharField(help_text='Ex: Programação, Artesanato, Línguas', max_length=100)),
                ('foto', models.ImageField(blank=True, null=True, upload_to='aulas/')),
                ('ativo', models.BooleanField(default=True)),
                ('criado_em', models.DateTimeField(auto_now_add=True)),
                ('atualizado_em', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['-criado_em'],
            },
        ),
    ]
