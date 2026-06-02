from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
from .validators import validar_telefone
from .validators import (
    validar_telefone,
    validar_tamanho_video
)


class Perfil(models.Model):
	GENERO_M = 'M'
	GENERO_F = 'F'

	GENERO_CHOICES = [
		(GENERO_M, 'Homem'),
		(GENERO_F, 'Mulher'),
	]

	usuario = models.OneToOneField(
		User,
		on_delete=models.CASCADE,
		related_name='perfil'
	)

	genero = models.CharField(max_length=1, blank=True, null=True)

	foto_perfil = models.ImageField(
		upload_to='perfis/',
		null=True,
		blank=True,
		validators=[
			FileExtensionValidator(
				allowed_extensions=['jpg', 'jpeg', 'png', 'webp']
			)
		]
	)

	chave_recuperacao = models.CharField(
		max_length=255,
		blank=True,
		default=''
	)

	telefone = models.CharField(
		max_length=20,
		blank=True,
		validators=[validar_telefone],
		help_text='Formato: (XX) 9XXXX-XXXX'
	)

	bairro = models.CharField(
		max_length=100,
		blank=True
	)

	endereco = models.CharField(
		max_length=255,
		blank=True
	)

	bio = models.TextField(blank=True)

	criado_em = models.DateTimeField(
		auto_now_add=True,
		null=True
	)

	def __str__(self):
		return f"Perfil {self.usuario.username}"


class Anuncio(models.Model):
	CATEGORIA_CHOICES = [
		('alimento', 'Alimento'),
		('roupa', 'Roupa'),
		('ferramenta', 'Ferramenta'),
		('livro', 'Livro'),
		('eletronico', 'Eletrônico'),
		('aula', 'Aula / material educativo'),
		('outro', 'Outro'),
	]

	TIPO_CHOICES = [
		('doacao', 'Doação'),
		('emprestimo', 'Empréstimo'),
	]

	usuario = models.ForeignKey(
		User,
		on_delete=models.CASCADE,
		related_name='anuncios'
	)

	titulo = models.CharField(max_length=200)

	descricao = models.TextField()

	categoria = models.CharField(
		max_length=20,
		choices=CATEGORIA_CHOICES
	)

	tipo = models.CharField(
		max_length=20,
		choices=TIPO_CHOICES,
		default='doacao'
	)

	foto = models.ImageField(
		upload_to='anuncios/',
		null=True,
		blank=True,
		validators=[
			FileExtensionValidator(
				allowed_extensions=['jpg', 'jpeg', 'png', 'webp']
			)
		]
	)

	localizacao = models.CharField(
		max_length=255,
		default="N/A"
	)

	telefone_contato = models.CharField(
		max_length=20,
		blank=True,
		validators=[validar_telefone],
		help_text='Formato: (XX) 9XXXX-XXXX'
	)

	data_validade = models.DateField(
		null=True,
		blank=True
	)

	marca_alimento = models.CharField(
		max_length=100,
		blank=True
	)

	tamanho_roupa = models.CharField(
		max_length=40,
		blank=True
	)

	tecido_roupa = models.CharField(
		max_length=120,
		blank=True
	)

	url_material = models.URLField(blank=True)

	arquivo_material = models.FileField(
		upload_to='anuncios/materiais/',
		null=True,
		blank=True,
		validators=[
			FileExtensionValidator(
				allowed_extensions=[
					'pdf',
					'doc',
					'docx',
					'ppt',
					'pptx',
					'zip'
				]
			)
		]
	)

	extra_campos = models.JSONField(
		blank=True,
		default=dict
	)

	dias_emprestimo = models.PositiveIntegerField(
		null=True,
		blank=True
	)

	ativo = models.BooleanField(default=True)

	criado_em = models.DateTimeField(
		auto_now_add=True
	)

	atualizado_em = models.DateTimeField(
		auto_now=True
	)

	class Meta:
		ordering = ['-criado_em']

	def __str__(self):
		return f"{self.titulo} - {self.usuario.username}"


class Aula(models.Model):
	usuario = models.ForeignKey(
		User,
		on_delete=models.CASCADE,
		related_name='aulas',
		null=True,
		blank=True,
	)

	titulo = models.CharField(max_length=200)

	descricao = models.TextField()

	conteudo = models.TextField(blank=True)

	url_video = models.URLField(blank=True)

	arquivo_video = models.FileField(
		upload_to='aulas/videos/',
		null=True,
		blank=True,
		validators=[
			FileExtensionValidator(
				allowed_extensions=[
					'mp4',
					'mov',
					'avi',
					'mkv'
				]
			),
			validar_tamanho_video
		]
	)

	email = models.EmailField(blank=True)

	telefone = models.CharField(
		max_length=20,
		blank=True,
		validators=[validar_telefone],
		help_text='Formato: (XX) 9XXXX-XXXX'
	)

	localizacao = models.CharField(
		max_length=255,
		blank=True,
		default=''
	)

	horario = models.CharField(
		max_length=100,
		blank=True,
		default=''
	)

	categoria = models.CharField(max_length=100)

	foto = models.ImageField(
		upload_to='aulas/',
		null=True,
		blank=True,
		validators=[
			FileExtensionValidator(
				allowed_extensions=['jpg', 'jpeg', 'png', 'webp']
			)
		]
	)

	ativo = models.BooleanField(default=True)

	criado_em = models.DateTimeField(
		auto_now_add=True
	)

	atualizado_em = models.DateTimeField(
		auto_now=True
	)

	class Meta:
		ordering = ['-criado_em']

	def __str__(self):
		nome = (
			self.usuario.get_short_name()
			or self.usuario.username
		) if self.usuario else "Professor"

		return f"{self.titulo} - {nome}"

	def nome_exibicao(self):
		if self.usuario:
			return (
				self.usuario.get_short_name()
				or self.usuario.username
			)

		return "Professor"


class LikeAula(models.Model):
	usuario = models.ForeignKey(
		User,
		on_delete=models.CASCADE,
		related_name='likes_em_aulas'
	)

	aula = models.ForeignKey(
		Aula,
		on_delete=models.CASCADE,
		related_name='likes'
	)

	criado_em = models.DateTimeField(
		auto_now_add=True
	)

	class Meta:
		constraints = [
			models.UniqueConstraint(
				fields=['usuario', 'aula'],
				name='unique_like_aula_usuario',
			),
		]

		ordering = ['-criado_em']

	def __str__(self):
		return f"{self.usuario.username} ♥ {self.aula_id}"


class AvaliacaoPerfil(models.Model):
	avaliador = models.ForeignKey(
		User,
		on_delete=models.CASCADE,
		related_name='avaliacoes_perfil_feitas'
	)

	avaliado = models.ForeignKey(
		User,
		on_delete=models.CASCADE,
		related_name='avaliacoes_perfil_recebidas'
	)

	nota = models.IntegerField(
		choices=[(i, i) for i in range(1, 6)]
	)

	comentario = models.TextField()

	criado_em = models.DateTimeField(
		auto_now_add=True
	)

	atualizado_em = models.DateTimeField(
		auto_now=True
	)

	class Meta:
		ordering = ['-criado_em']

		constraints = [
			models.UniqueConstraint(
				fields=['avaliador', 'avaliado'],
				name='unique_avaliacao_perfil_par',
			),
		]

	def __str__(self):
		return (
			f"{self.avaliador.username} → "
			f"{self.avaliado.username}: "
			f"{self.nota}⭐"
		)


class Denuncia(models.Model):
	TIPO_PERFIL = 'perfil'
	TIPO_ANUNCIO = 'anuncio'
	TIPO_AULA = 'aula'

	TIPO_CHOICES = [
		(TIPO_PERFIL, 'Perfil'),
		(TIPO_ANUNCIO, 'Anúncio'),
		(TIPO_AULA, 'Aula'),
	]

	MOTIVO_CHOICES = [
		('spam', 'Spam ou propaganda'),
		('ofensa', 'Ofensas ou assédio'),
		('enganoso', 'Conteúdo enganoso ou ilegal'),
		('outro', 'Outro'),
	]

	denunciante = models.ForeignKey(
		User,
		on_delete=models.CASCADE,
		related_name='denuncias_feitas'
	)

	denunciado = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    related_name='denuncias_recebidas',
    null=True,
    blank=True
	)

	tipo = models.CharField(
		max_length=20,
		choices=TIPO_CHOICES
	)

	objeto_id = models.PositiveIntegerField()

	motivo = models.CharField(
		max_length=20,
		choices=MOTIVO_CHOICES
	)

	descricao = models.TextField()

	criado_em = models.DateTimeField(
		auto_now_add=True
	)

	class Meta:
		ordering = ['-criado_em']

		indexes = [
			models.Index(
				fields=[
					'denunciante',
					'tipo',
					'objeto_id',
					'criado_em'
				]
			),
		]

	def __str__(self):
		return (
			f"Denúncia "
			f"{self.get_tipo_display()} "
			f"#{self.objeto_id} "
			f"por {self.denunciante.username}"
		)