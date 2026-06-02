from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from app import views

urlpatterns = [
    path('', views.pag_inicial, name='inicial'),
    path('login/', views.pag_login, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('principal/', views.pag_principal, name='principal'),
    path('criar-anuncio/', views.criar_anuncio, name='criar_anuncio'),
    path('anuncio/<int:id>/editar/', views.editar_anuncio, name='editar_anuncio'),
    path('anuncio/<int:id>/deletar/', views.deletar_anuncio, name='deletar_anuncio'),
    path('anuncio/<int:id>/dados/', views.obter_dados_anuncio, name='obter_dados_anuncio'),
    path('anuncio/<int:id>/toggle-privacidade/', views.toggle_privacidade_anuncio, name='toggle_privacidade_anuncio'),
    path('perfil/<str:username>/', views.perfil_usuario, name='perfil_username'),
    path('usuario/<str:username>/avaliar/', views.avaliar_usuario, name='avaliar_usuario'),
    path('denunciar/', views.denunciar, name='denunciar'),
    path('aulas/publicar/', views.criar_aula, name='criar_aula'),
    path('aulas/<int:pk>/like/', views.toggle_like_aula, name='toggle_like_aula'),
    path('aulas/<int:pk>/dados/', views.obter_dados_aula, name='obter_dados_aula'),
    path('aulas/<int:pk>/editar/', views.editar_aula, name='editar_aula'),
    path('aulas/<int:pk>/deletar/', views.deletar_aula, name='deletar_aula'),
    path('aulas/<int:pk>/toggle-privacidade/', views.toggle_privacidade_aula, name='toggle_privacidade_aula'),
    path('aulas/<int:pk>/', views.detalhe_aula, name='detalhe_aula'),
    path('conta/recuperar/validar/', views.api_validar_chave_recuperacao, name='recuperar_validar'),
    path('conta/recuperar/redefinir/', views.redefinir_senha_recuperacao, name='recuperar_redefinir'),
    path('administracao/denuncias/', views.lista_denuncias_admin, name='admin_denuncias'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)