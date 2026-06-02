from django.urls import path
from app import views

urlpatterns = [
	path('', views.pag_inicial, name='inicial'),
	path('login/', views.pag_login, name='login'),
	path('conta/recuperar/validar/',views.validar_chave_recuperacao,name='validar_chave_recuperacao'),
	path('conta/recuperar/redefinir/',views.redefinir_senha_recuperacao,name='redefinir_senha_recuperacao'),
	path('logout/', views.logout_user, name='logout'),
	path('principal/', views.pag_principal, name='principal'),
	path('criar-anuncio/', views.criar_anuncio, name='criar_anuncio'),
	path('anuncio/<int:id>/dados/', views.obter_dados_anuncio, name='obter_dados_anuncio'),
	path('anuncio/<int:id>/editar/', views.editar_anuncio, name='editar_anuncio'),
	path('anuncio/<int:id>/deletar/', views.deletar_anuncio, name='deletar_anuncio'),
	path('perfil/<str:username>/', views.perfil_usuario, name='perfil'),
	path('avaliar/<str:username>/', views.avaliar_usuario, name='avaliar'),
	path('aulas/<int:pk>/', views.detalhe_aula, name='detalhe_aula'),
	path('aulas/<int:pk>/like/', views.toggle_like_aula, name='toggle_like_aula'),
	path('denunciar/', views.denunciar, name='denunciar'),
]