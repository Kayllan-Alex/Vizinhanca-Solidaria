from django import forms
from .models import Anuncio, Perfil, AvaliacaoPerfil
from django.contrib.auth.models import User
from .validators import formatar_telefone, limpar_telefone


class TelefoneWidget(forms.TextInput):
	template_name = 'widgets/telefone_widget.html'
	
	def __init__(self, attrs=None):
		default_attrs = {
			'class': 'input-campo',
			'type': 'tel',
			'placeholder': '(85) 99999-9999',
			'maxlength': '15',
			'inputmode': 'numeric',
		}
		if attrs:
			default_attrs.update(attrs)
		super().__init__(attrs=default_attrs)


class EditarPerfilForm(forms.ModelForm):
	class Meta:
		model = Perfil
		fields = ['foto_perfil', 'telefone', 'bairro', 'endereco', 'bio']
		widgets = {
			'foto_perfil': forms.FileInput(attrs={'class': 'input-campo'}),
			'telefone': TelefoneWidget(),
			'bairro': forms.TextInput(attrs={'class': 'input-campo'}),
			'endereco': forms.TextInput(attrs={'class': 'input-campo'}),
			'bio': forms.Textarea(attrs={'class': 'input-campo textarea-campo', 'rows': 4})
		}
	
	def clean_telefone(self):
		telefone = self.cleaned_data.get('telefone', '')
		if telefone:
			telefone = formatar_telefone(telefone)
		return telefone

class CriarAnuncioForm(forms.ModelForm):
	class Meta:
		model = Anuncio

		fields = [
			'titulo',
			'descricao',
			'categoria',
			'tipo',
			'localizacao',
			'foto',
			'data_validade',
			'marca_alimento',
			'tamanho_roupa',
			'tecido_roupa',
			'url_material',
			'arquivo_material',
			'dias_emprestimo',
		]

		widgets = {
			'titulo': forms.TextInput(attrs={
				'class': 'input-campo',
				'placeholder': 'Ex: Furadeira Bosch 650W'
			}),

			'descricao': forms.Textarea(attrs={
				'class': 'input-campo textarea-campo',
				'rows': 4,
				'placeholder': 'Descreva o item...'
			}),

			'categoria': forms.Select(attrs={
				'class': 'input-campo'
			}),

			'tipo': forms.Select(attrs={
				'class': 'input-campo'
			}),

			'localizacao': forms.TextInput(attrs={
				'class': 'input-campo'
			}),
		}