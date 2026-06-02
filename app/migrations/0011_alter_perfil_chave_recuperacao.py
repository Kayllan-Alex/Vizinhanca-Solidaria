from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0010_anuncio_telefone_contato_alter_aula_telefone_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='perfil',
            name='chave_recuperacao',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
    ]
