from django.contrib import admin
from .models import (
    Perfil,
    Anuncio,
    Aula,
    AvaliacaoPerfil,
    Denuncia,
    LikeAula
)

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = [
        'usuario',
        'telefone',
        'bairro',
        'chave_recuperacao'
    ]

    search_fields = [
        'usuario__username',
        'bairro'
    ]
    
@admin.register(Anuncio)
class AnuncioAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'usuario', 'categoria', 'tipo', 'ativo', 'criado_em']
    list_filter = ['categoria', 'tipo', 'ativo', 'criado_em']
    search_fields = ['titulo', 'usuario__username']


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'usuario', 'categoria', 'localizacao', 'ativo', 'criado_em']
    list_filter = ['categoria', 'ativo', 'criado_em']
    search_fields = ['titulo', 'categoria', 'usuario__username']

    fieldsets = (
        ('Publicação', {
            'fields': (
                'usuario',
                'titulo',
                'descricao',
                'conteudo',
                'categoria',
                'url_video',
                'arquivo_video',
                'foto'
            )
        }),
        ('Contato', {
            'fields': (
                'email',
                'telefone'
            )
        }),
        ('Detalhes', {
            'fields': (
                'localizacao',
                'horario',
                'ativo'
            )
        }),
    )

@admin.register(AvaliacaoPerfil)
class AvaliacaoPerfilAdmin(admin.ModelAdmin):
    list_display = ['avaliador', 'avaliado', 'nota', 'criado_em']
    list_filter = ['nota', 'criado_em']
    search_fields = ['avaliador__username', 'avaliado__username', 'comentario']


@admin.register(LikeAula)
class LikeAulaAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'aula', 'criado_em']
    search_fields = ['usuario__username', 'aula__titulo']


@admin.register(Denuncia)
class DenunciaAdmin(admin.ModelAdmin):
    list_display = ['denunciante', 'tipo', 'objeto_id', 'motivo', 'criado_em']
    list_filter = ['tipo', 'motivo', 'criado_em']
    search_fields = ['descricao', 'denunciante__username']
    readonly_fields = ['criado_em']