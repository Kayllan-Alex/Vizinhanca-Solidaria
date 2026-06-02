from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password, make_password
from django.utils import timezone
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from django.core.files.images import get_image_dimensions
from django.conf import settings
from datetime import timedelta
import mimetypes
from django.db.models import Avg, Count, Exists, OuterRef, Value, BooleanField
from .models import Anuncio, Perfil, Aula, AvaliacaoPerfil, Denuncia, LikeAula
from .forms import EditarPerfilForm, CriarAnuncioForm
from .media_utils import youtube_embed_url
from .validators import formatar_telefone, limpar_telefone
from django.db import IntegrityError
import json
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth.hashers import check_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
import time
import logging

def redefinir_senha_recuperacao(request):
    if request.method != 'POST':
        return JsonResponse({
            'ok': False,
            'msg': 'Método inválido.'
        })

    login = request.POST.get('login', '').strip()
    chave = request.POST.get('chave', '').strip()

    password1 = request.POST.get('password1', '')
    password2 = request.POST.get('password2', '')

    if password1 != password2:
        return JsonResponse({
            'ok': False,
            'msg': 'As senhas não coincidem.'
        })

    user = User.objects.filter(username=login).first()

    if not user:
        user = User.objects.filter(email=login).first()

    if not user:
        return JsonResponse({
            'ok': False,
            'msg': 'Usuário não encontrado.'
        })

    perfil = user.perfil

    if not check_password(chave, perfil.chave_recuperacao):
        return JsonResponse({
            'ok': False,
            'msg': 'Chave inválida.'
        })

    try:
        validate_password(password1, user)
    except ValidationError as e:
        return JsonResponse({
            'ok': False,
            'msg': ' '.join(e.messages)
        })

    user.set_password(password1)
    user.save()

    return JsonResponse({
        'ok': True,
        'msg': 'Senha alterada com sucesso.'
    })


def validar_chave_recuperacao(request):
    if request.method != 'POST':
        return JsonResponse({
            'ok': False,
            'msg': 'Método inválido.'
        })

    login = request.POST.get('login', '').strip()
    chave = request.POST.get('chave', '').strip()

    if not login or not chave:
        return JsonResponse({
            'ok': False,
            'msg': 'Preencha os campos.'
        })

    user = User.objects.filter(username=login).first()

    if not user:
        user = User.objects.filter(email=login).first()

    if not user:
        return JsonResponse({
            'ok': False,
            'msg': 'Usuário não encontrado.'
        })

    perfil = user.perfil

    if not perfil.chave_recuperacao:
        return JsonResponse({
            'ok': False,
            'msg': 'Conta sem chave cadastrada.'
        })

    if not check_password(chave, perfil.chave_recuperacao):
        return JsonResponse({
            'ok': False,
            'msg': 'Chave incorreta.'
        })

    return JsonResponse({
        'ok': True
    })


def _requisicao_ajax(request):
    return request.headers.get('X-Requested-With') == 'XMLHttpRequest'


def atualizar_media_avaliacao_perfil(usuario):
    agg = AvaliacaoPerfil.objects.filter(avaliado=usuario).aggregate(m=Avg('nota'))
    media = agg['m'] or 0

    try:
        usuario.perfil
    except Perfil.DoesNotExist:
        Perfil.objects.create(usuario=usuario)

    return round(float(media), 2)

def usuario_por_login_ident(ident):
    ident = (ident or '').strip()
    if not ident:
        return None
    if '@' in ident:
        return User.objects.filter(email__iexact=ident).first()
    return User.objects.filter(username__iexact=ident).first()


def validar_arquivo_imagem(arquivo):
    if not arquivo:
        return True, None

    if arquivo.size > settings.FILE_UPLOAD_MAX_MEMORY_SIZE:
        return False, "Arquivo muito grande. Máximo 5MB."

    mime_type, _ = mimetypes.guess_type(arquivo.name)

    if mime_type is None or not mime_type.startswith('image/'):
        return False, "O arquivo enviado não é uma imagem."

    try:
        width, height = get_image_dimensions(arquivo)
        if width is None or height is None:
            return False, "Arquivo não é uma imagem válida."
    except Exception:
        return False, "Erro ao validar imagem."

    return True, None


def validar_arquivo_material(arquivo):
    if not arquivo:
        return True, None
    max_size = getattr(settings, 'MAX_MATERIAL_UPLOAD_SIZE', 25 * 1024 * 1024)
    if arquivo.size > max_size:
        return False, 'Arquivo muito grande. Máximo 25MB.'
    mime_type, _ = mimetypes.guess_type(arquivo.name)
    allowed = getattr(
        settings,
        'ALLOWED_MATERIAL_MIMETYPES',
        ['application/pdf', 'application/zip', 'video/mp4', 'video/webm'],
    )
    if mime_type not in allowed:
        return False, 'Formato não permitido. Use PDF, ZIP, MP4 ou WebM.'
    return True, None


def validar_arquivo_video(arquivo):
    if not arquivo:
        return True, None
    max_size = getattr(settings, 'MAX_VIDEO_UPLOAD_SIZE', 50 * 1024 * 1024)
    if arquivo.size > max_size:
        return False, f'Vídeo muito grande. Máximo {max_size // (1024*1024)}MB.'
    mime_type, _ = mimetypes.guess_type(arquivo.name)
    allowed = getattr(settings, 'ALLOWED_VIDEO_MIMETYPES', ['video/mp4', 'video/webm'])
    if mime_type not in allowed:
        return False, 'Formato de vídeo não permitido. Use MP4 ou WebM.'
    return True, None


def saudacao_por_genero(user):
    nome = (user.first_name or user.username or '').strip() or user.username
    try:
        g = user.perfil.genero
    except Perfil.DoesNotExist:
        g = None
    if g == Perfil.GENERO_M:
        return f'Seja bem-vindo, {nome}!'
    if g == Perfil.GENERO_F:
        return f'Seja bem-vinda, {nome}!'
    return f'Olá, {nome}!'

def contato_email(request):
    email = request.GET.get("email")
    nome = request.GET.get("nome")
    return render(request, "contato_email.html", {
        "email": email,
        "nome": nome,
    })
    
def pag_inicial(request):
    if request.user.is_authenticated:
        return redirect('principal')
    anuncios_recentes = Anuncio.objects.filter(ativo=True).order_by('-criado_em')[:6]
    stats = {
        'total_anuncios': Anuncio.objects.filter(ativo=True).count(),
        'total_usuarios': User.objects.count(),
        'categorias': dict(Anuncio.CATEGORIA_CHOICES),
    }
    context = {
        'anuncios_recentes': anuncios_recentes,
        'stats': stats,
    }
    return render(request, 'pagInicial.html', context)

def pag_login(request):
    if request.user.is_authenticated:
        return redirect('principal')
    if request.method == 'POST':
        if request.POST.get('cadastrar'):
            first_name = request.POST.get('first_name', '').strip()
            email = request.POST.get('email', '').strip()
            username = request.POST.get('username', '').strip()
            telefone = request.POST.get('telefone', '').strip()
            password1 = request.POST.get('password1', '')
            password2 = request.POST.get('password2', '')
            chave = request.POST.get('chave_recuperacao', '').strip()
            bairro = request.POST.get('bairro', '').strip()
            endereco = request.POST.get('endereco', '').strip()
            genero = request.POST.get('genero')

            if not username or not email or not password1:
                messages.error(request, 'Preencha todos os campos obrigatórios.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

            if telefone:
                telefone_limpo = limpar_telefone(telefone)
                if len(telefone_limpo) != 11:
                    messages.error(request, 'Telefone deve conter 11 dígitos (ex: 85 99999-9999).')
                    context = {'form_data': request.POST}
                    return render(request, 'pagLogin.html', context)

            if len(chave) < 3 or len(chave) > 64:
                messages.error(request, 'A chave caso esqueça senha deve ter entre 3 e 64 caracteres.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

            if password1 != password2:
                messages.error(request, 'Senhas não correspondem.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

            if User.objects.filter(username=username).exists():
                messages.error(request, 'Este usuário já existe.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

            if User.objects.filter(email=email).exists():
                messages.error(request, 'Este email já está cadastrado.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

            try:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password1,
                    first_name=first_name
                )

                perfil = user.perfil

                if telefone:
                    perfil.telefone = formatar_telefone(telefone)

                perfil.chave_recuperacao = make_password(chave)
                perfil.bairro = bairro
                perfil.endereco = endereco
                perfil.genero = genero

                if genero in (Perfil.GENERO_M, Perfil.GENERO_F):
                    perfil.genero = genero

                if 'foto_perfil' in request.FILES:
                    foto = request.FILES['foto_perfil']

                    valido, erro = validar_arquivo_imagem(foto)

                    if not valido:
                        try:
                            user.delete()
                        except Exception:
                            logging.getLogger(__name__).exception("Erro ao deletar usuário após falha na validação da foto")
                        messages.error(request, erro)
                        context = {'form_data': request.POST}
                        return render(request, 'pagLogin.html', context)

                    perfil.foto_perfil = foto
                    try:
                        logging.getLogger(__name__).debug(
                            "Recebido foto_perfil para novo usuário=%s nome=%s size=%s",
                            username,
                            getattr(foto, 'name', None),
                            getattr(foto, 'size', None),
                        )
                    except Exception:
                        pass

                perfil.save()
                logging.getLogger(__name__).debug("Perfil salvo com sucesso para usuário=%s foto=%s",
                                                  username,
                                                  getattr(perfil.foto_perfil, 'name', None))

                login(request, user)

                msg_ok = saudacao_por_genero(user)

                messages.success(
                    request,
                    f'{msg_ok} Sua conta foi criada.'
                )

                return redirect('principal')

            except Exception as e:
                logging.getLogger(__name__).exception("Erro ao cadastrar: %s", e)
                messages.error(request, f'Erro ao cadastrar: {str(e)}')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)
        else:
            username = request.POST.get('login_usuario', '').strip()
            email = request.POST.get('login_email', '').strip()
            password = request.POST.get('password', '').strip()

            if not username or not email or not password:
                messages.error(request, 'Preencha usuário, e-mail e senha.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

            try:
                candidato = User.objects.get(
                    username__iexact=username,
                    email__iexact=email
                )
            except User.DoesNotExist:
                candidato = None

            if candidato is None:
                messages.error(request, 'Dados de login incorretos.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

            user = authenticate(
                request,
                username=candidato.username,
                password=password
            )

            if user is not None:
                login(request, user)
                messages.success(request, saudacao_por_genero(user))
                return redirect('principal')
            else:
                messages.error(request, 'Usuário ou senha incorretos.')
                context = {'form_data': request.POST}
                return render(request, 'pagLogin.html', context)

    return render(request, 'pagLogin.html')


@require_POST
def api_validar_chave_recuperacao(request):
    if not _requisicao_ajax(request):
        return JsonResponse({'ok': False, 'msg': 'Requisição inválida.'}, status=400)
    ident = (request.POST.get('login') or '').strip()
    chave = (request.POST.get('chave') or '').strip()
    if not ident or not chave:
        return JsonResponse({'ok': False, 'msg': 'Preencha usuário ou e-mail e a chave.'}, status=400)
    user = usuario_por_login_ident(ident)
    if not user:
        return JsonResponse({'ok': False, 'msg': 'Usuário não encontrado.'}, status=404)
    try:
        perfil = user.perfil
    except Perfil.DoesNotExist:
        return JsonResponse({'ok': False, 'msg': 'Perfil incompleto. Cadastre uma chave em Editar perfil.'}, status=400)
    if not perfil.chave_recuperacao:
        return JsonResponse({'ok': False, 'msg': 'Nenhuma chave de recuperação cadastrada.'}, status=400)
    if not check_password(chave, perfil.chave_recuperacao):
        return JsonResponse({'ok': False, 'msg': 'Chave incorreta.'}, status=400)
    return JsonResponse({'ok': True})


def logout_user(request):
    try:
        logout(request)
    except Exception:
        logging.getLogger(__name__).exception("Erro em logout")
    return redirect('inicial')


@login_required(login_url='login')
def pag_principal(request):
    perfil = None
    try:
        perfil = request.user.perfil
    except Perfil.DoesNotExist:
        perfil = Perfil.objects.create(usuario=request.user)
    
    if request.method == 'POST':
        
        request.user.first_name = request.POST.get('first_name', request.user.first_name).strip()
        request.user.email = request.POST.get('email', request.user.email).strip()
        request.user.save()

        perfil.telefone = formatar_telefone(request.POST.get('telefone', '').strip())
        perfil.bairro = request.POST.get('bairro', '').strip()
        perfil.endereco = request.POST.get('endereco', '').strip()
        perfil.bio = request.POST.get('bio', '').strip()
        g = (request.POST.get('genero') or '').strip()
        if g in (Perfil.GENERO_M, Perfil.GENERO_F):
            perfil.genero = g

        if 'foto_perfil' in request.FILES:
            foto = request.FILES['foto_perfil']
            valido, erro = validar_arquivo_imagem(foto)
            if not valido:
                messages.error(request, erro)
            else:
                perfil.foto_perfil = foto
                logging.getLogger(__name__).debug("Upload foto_perfil user=%s file=%s size=%s",
                                                   request.user.username,
                                                   getattr(foto, 'name', None),
                                                   getattr(foto, 'size', None))

        try:
            perfil.save()
            try:
                if getattr(perfil, 'foto_perfil', None) and getattr(perfil.foto_perfil, 'name', None):
                    ok = perfil.foto_perfil.storage.exists(perfil.foto_perfil.name)
                    logging.getLogger(__name__).debug("storage.exists=%s name=%s", ok, perfil.foto_perfil.name)
            except Exception:
                logging.getLogger(__name__).exception("Erro em storage.exists durante pag_principal")

            messages.success(request, 'Perfil atualizado com sucesso!')
            return redirect(f"{reverse('principal')}?secao=perfil")
        except Exception as e:
            logging.getLogger(__name__).exception("Erro ao salvar perfil: %s", e)
            messages.error(request, f'Erro ao atualizar perfil: {str(e)}')
            return redirect(f"{reverse('principal')}?secao=perfil")

    anuncios = Anuncio.objects.filter(ativo=True).order_by('-criado_em')
    meus_anuncios = request.user.anuncios.select_related('usuario', 'usuario__perfil').all()
    meus_anuncios_ativos = meus_anuncios.filter(ativo=True)
    meus_anuncios_inativos = meus_anuncios.filter(ativo=False)
    minhas_aulas_ativas = Aula.objects.filter(usuario=request.user, ativo=True)
    minhas_aulas_inativas = Aula.objects.filter(usuario=request.user, ativo=False)

    # contagens combinadas (anúncios + aulas) para exibição em 'Minhas Publicações'
    minhas_publicacoes_ativas_count = meus_anuncios_ativos.count() + minhas_aulas_ativas.count()
    minhas_publicacoes_inativas_count = meus_anuncios_inativos.count() + minhas_aulas_inativas.count()

    aulas_base = (
        Aula.objects.filter(ativo=True, usuario__isnull=False)
        .select_related('usuario', 'usuario__perfil')
        .annotate(likes_count=Count('likes', distinct=True))
    )
    if request.user.is_authenticated:
        aulas = aulas_base.annotate(
            user_liked=Exists(
                LikeAula.objects.filter(aula_id=OuterRef('pk'), usuario_id=request.user.id)
            )
        ).order_by('-criado_em')
    else:
        aulas = aulas_base.annotate(user_liked=Value(False, output_field=BooleanField())).order_by('-criado_em')

    context = {
        'perfil': perfil,
        'anuncios': anuncios,
        'meus_anuncios_ativos': meus_anuncios_ativos,
        'meus_anuncios_inativos': meus_anuncios_inativos,
        'aulas': aulas,
        'categorias_anuncio': Anuncio.CATEGORIA_CHOICES,
        'tipos_anuncio': Anuncio.TIPO_CHOICES,
        'saudacao_inicio': saudacao_por_genero(request.user),
        'mostrar_link_denuncias_admin': request.user.is_staff,
        'minhas_aulas_ativas': minhas_aulas_ativas,
        'minhas_aulas_inativas': minhas_aulas_inativas,
        'minhas_publicacoes_ativas_count': minhas_publicacoes_ativas_count,
        'minhas_publicacoes_inativas_count': minhas_publicacoes_inativas_count,
    }

    return render(request, 'pagPrincipal.html', context)


def _build_extra_campos_anuncio(request, categoria):
    extra_campos = {}

    if categoria == 'roupa':
        nivel_desgaste = request.POST.get('nivel_desgaste_roupa', '').strip()
        if nivel_desgaste:
            extra_campos['nivel_desgaste'] = nivel_desgaste

    elif categoria == 'ferramenta':
        marca = request.POST.get('marca_ferramenta', '').strip()
        desgaste = request.POST.get('desgaste_ferramenta', '').strip()
        condicao = request.POST.get('condicao_ferramenta', '').strip()
        if marca:
            extra_campos['marca'] = marca
        if desgaste:
            extra_campos['desgaste'] = desgaste
        if condicao:
            extra_campos['condicao'] = condicao

    elif categoria == 'livro':
        autor = request.POST.get('autor_livro', '').strip()
        estado = request.POST.get('estado_livro', '').strip()
        edicao = request.POST.get('edicao_livro', '').strip()
        if autor:
            extra_campos['autor'] = autor
        if estado:
            extra_campos['estado'] = estado
        if edicao:
            extra_campos['edicao'] = edicao

    elif categoria == 'eletronico':
        marca = request.POST.get('marca_eletronico', '').strip()
        estado = request.POST.get('estado_funcionamento', '').strip()
        acessorios = request.POST.get('acessorios_eletronico', '').strip()
        if marca:
            extra_campos['marca'] = marca
        if estado:
            extra_campos['estado_funcionamento'] = estado
        if acessorios:
            extra_campos['acessorios'] = acessorios

    elif categoria == 'outro':
        detalhe = request.POST.get('campo_outro_1', '').strip()
        if detalhe:
            extra_campos['detalhe'] = detalhe

    return extra_campos


@login_required(login_url='login')
def criar_anuncio(request):
    if request.method == 'POST':
        form = CriarAnuncioForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                anuncio = form.save(commit=False)
                anuncio.usuario = request.user
                anuncio.extra_campos = _build_extra_campos_anuncio(request, anuncio.categoria)
                anuncio.save()
                messages.success(request, 'Anúncio criado com sucesso!')
                return redirect('principal')
            except Exception:
                logging.getLogger(__name__).exception('Erro ao criar anúncio')
                messages.error(request, 'Erro ao criar anúncio.')
    else:
        form = CriarAnuncioForm()
    return render(request, 'criar_anuncio.html', {'form': form})


@login_required(login_url='login')
def editar_anuncio(request, id):
    anuncio = get_object_or_404(Anuncio, id=id, usuario=request.user)
    if request.method == 'POST':
        form = CriarAnuncioForm(request.POST, request.FILES, instance=anuncio)
        if form.is_valid():
            anuncio = form.save(commit=False)
            ativo = request.POST.get('ativo')
            if ativo == 'off':
                anuncio.ativo = False
            elif ativo == 'on':
                anuncio.ativo = True
            anuncio.extra_campos = _build_extra_campos_anuncio(request, anuncio.categoria)
            anuncio.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'ok', 'mensagem': 'Anúncio atualizado.'})
            messages.success(request, 'Anúncio atualizado.')
            return redirect('principal')
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse(
                {
                    'status': 'error',
                    'mensagem': 'Não foi possível atualizar o anúncio.',
                    'errors': form.errors,
                },
                status=400,
            )
    else:
        form = CriarAnuncioForm(instance=anuncio)
    return render(request, 'editar_anuncio.html', {'form': form, 'anuncio': anuncio})


@login_required(login_url='login')
def deletar_anuncio(request, id):
    anuncio = get_object_or_404(Anuncio, id=id, usuario=request.user)
    anuncio.delete()
    messages.success(request, 'Anúncio removido.')
    return redirect('principal')


def obter_dados_anuncio(request, id):
    try:
        anuncio = Anuncio.objects.get(id=id, usuario=request.user)
        return JsonResponse({
            'id': anuncio.id,
            'titulo': anuncio.titulo,
            'descricao': anuncio.descricao,
            'localizacao': anuncio.localizacao,
            'telefone_contato': anuncio.telefone_contato,
            'categoria': anuncio.categoria,
            'tipo': anuncio.tipo,
            'data_validade': anuncio.data_validade.isoformat() if anuncio.data_validade else '',
            'marca_alimento': getattr(anuncio, 'marca_alimento', '') or '',
            'tamanho_roupa': getattr(anuncio, 'tamanho_roupa', '') or '',
            'tecido_roupa': getattr(anuncio, 'tecido_roupa', '') or '',
            'marca_roupa': getattr(anuncio, 'marca_roupa', '') or '',
            'url_material': getattr(anuncio, 'url_material', '') or '',
            'dias_emprestimo': getattr(anuncio, 'dias_emprestimo', '') or '',
            'extra_campos': getattr(anuncio, 'extra_campos', {}) or {},
            'ativo': getattr(anuncio, 'ativo', True),
        })
    except Anuncio.DoesNotExist:
        return JsonResponse({'error': 'Anúncio não encontrado.'}, status=404)


def perfil_usuario(request, username):
    user = get_object_or_404(User, username=username)
    try:
        perfil = user.perfil
    except Perfil.DoesNotExist:
        perfil = Perfil.objects.create(usuario=user)

    anuncios = Anuncio.objects.filter(usuario=user, ativo=True)
    media = atualizar_media_avaliacao_perfil(user)
    aulas_publicadas = (
        Aula.objects.filter(usuario=user, ativo=True)
        .select_related('usuario', 'usuario__perfil')
        .order_by('-criado_em')
    )

    context = {
    'usuario_perfil': user,
    'perfil': perfil,
    'anuncios': anuncios,
    'media_avaliacao': media,
    'aulas_publicadas': aulas_publicadas,
    }
    return render(request, 'perfil.html', context)


@login_required(login_url='login')
def avaliar_usuario(request, username):
    if request.method != 'POST':
        return JsonResponse({'ok': False, 'msg': 'Método inválido.'}, status=400)
    alvo = get_object_or_404(User, username=username)
    nota = int(request.POST.get('nota', 0))
    comentario = request.POST.get('comentario', '').strip()
    if nota < 1 or nota > 5:
        return JsonResponse({'ok': False, 'msg': 'Nota inválida.'}, status=400)
    AvaliacaoPerfil.objects.update_or_create(
        avaliador=request.user,
        avaliado=alvo,
        defaults={'nota': nota, 'comentario': comentario}
    )
    return JsonResponse({'ok': True})


@login_required(login_url='login')
def denunciar(request):
    if request.method != 'POST':
        return JsonResponse({'ok': False, 'msg': 'Método inválido.'}, status=400)
    tipo = request.POST.get('tipo')
    objeto_id = request.POST.get('objeto_id')
    motivo = request.POST.get('motivo')
    descricao = request.POST.get('descricao', '')
    if not tipo or not objeto_id or not motivo or len(descricao.strip()) < 10:
        return JsonResponse({
            'ok': False,
            'status': 'erro',
            'mensagem': 'Preencha todos os dados da denúncia.',
        }, status=400)
    try:
        objeto_id_int = int(objeto_id)
    except (TypeError, ValueError):
        return JsonResponse({
            'ok': False,
            'status': 'erro',
            'mensagem': 'Item denunciado inválido.',
        }, status=400)

    denunciado = User.objects.filter(id=request.POST.get('denunciado')).first()
    if denunciado is None:
        if tipo == Denuncia.TIPO_AULA:
            denunciado = User.objects.filter(
                id=Aula.objects.filter(id=objeto_id_int).values_list('usuario_id', flat=True).first()
            ).first()
        elif tipo == Denuncia.TIPO_ANUNCIO:
            denunciado = User.objects.filter(
                id=Anuncio.objects.filter(id=objeto_id_int).values_list('usuario_id', flat=True).first()
            ).first()

    Denuncia.objects.create(
        denunciante=request.user,
        denunciado=denunciado,
        tipo=tipo,
        objeto_id=objeto_id_int,
        motivo=motivo,
        descricao=descricao,
    )
    return JsonResponse({
        'ok': True,
        'status': 'ok',
        'mensagem': 'Denúncia registrada com sucesso.',
    })


@login_required(login_url='login')
def criar_aula(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo', '').strip()
        descricao = request.POST.get('descricao', '').strip()
        categoria = request.POST.get('categoria', '').strip()
        conteudo = request.POST.get('conteudo', '').strip()
        url_video = request.POST.get('url_video', '').strip()
        localizacao = request.POST.get('localizacao', '').strip()
        horario = request.POST.get('horario', '').strip()
        foto = request.FILES.get('foto')
        arquivo_video = request.FILES.get('arquivo_video')

        if not titulo or not descricao or not categoria:
            messages.error(request, 'Preencha título, descrição e categoria da aula.')
            return redirect(f"{reverse('principal')}?secao=publicar")

        if url_video and not youtube_embed_url(url_video):
            messages.error(request, 'Use um link válido do YouTube para o vídeo da aula.')
            return redirect(f"{reverse('principal')}?secao=publicar")

        valido, erro = validar_arquivo_imagem(foto)
        if not valido:
            messages.error(request, erro)
            return redirect(f"{reverse('principal')}?secao=publicar")

        valido, erro = validar_arquivo_video(arquivo_video)
        if not valido:
            messages.error(request, erro)
            return redirect(f"{reverse('principal')}?secao=publicar")

        Aula.objects.create(
            usuario=request.user,
            titulo=titulo,
            descricao=descricao,
            categoria=categoria,
            conteudo=conteudo,
            url_video=url_video,
            arquivo_video=arquivo_video,
            foto=foto,
            localizacao=localizacao,
            horario=horario,
        )
        messages.success(request, 'Aula criada.')
        return redirect(f"{reverse('principal')}?secao=aulas")
    return render(request, 'criar_aula.html')


@login_required(login_url='login')
def obter_dados_aula(request, pk):
    try:
        aula = Aula.objects.get(pk=pk, usuario=request.user)
        return JsonResponse({
            'id': aula.id,
            'titulo': aula.titulo,
            'descricao': aula.descricao,
            'categoria': aula.categoria,
            'conteudo': aula.conteudo or '',
            'url_video': aula.url_video or '',
            'localizacao': aula.localizacao or '',
            'horario': aula.horario or '',
            'ativo': aula.ativo,
        })
    except Aula.DoesNotExist:
        return JsonResponse({'error': 'Aula não encontrada.'}, status=404)


@login_required(login_url='login')
def editar_aula(request, pk):
    aula = get_object_or_404(Aula, pk=pk, usuario=request.user)
    if request.method == 'POST':
        titulo = request.POST.get('titulo', '').strip()
        descricao = request.POST.get('descricao', '').strip()
        categoria = request.POST.get('categoria', '').strip()
        conteudo = request.POST.get('conteudo', '').strip()
        url_video = request.POST.get('url_video', '').strip()
        localizacao = request.POST.get('localizacao', '').strip()
        horario = request.POST.get('horario', '').strip()
        foto = request.FILES.get('foto')
        arquivo_video = request.FILES.get('arquivo_video')

        if not titulo or not descricao or not categoria:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'ok': False,
                    'status': 'error',
                    'mensagem': 'Preencha título, descrição e categoria da aula.',
                }, status=400)
            messages.error(request, 'Preencha título, descrição e categoria da aula.')
            return redirect(f"{reverse('principal')}?secao=aulas")

        if url_video and not youtube_embed_url(url_video):
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'ok': False,
                    'status': 'error',
                    'mensagem': 'Use um link válido do YouTube para o vídeo da aula.',
                }, status=400)
            messages.error(request, 'Use um link válido do YouTube para o vídeo da aula.')
            return redirect(f"{reverse('principal')}?secao=aulas")

        if foto:
            valido, erro = validar_arquivo_imagem(foto)
            if not valido:
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({
                        'ok': False,
                        'status': 'error',
                        'mensagem': erro,
                    }, status=400)
                messages.error(request, erro)
                return redirect(f"{reverse('principal')}?secao=aulas")

        if arquivo_video:
            valido, erro = validar_arquivo_video(arquivo_video)
            if not valido:
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({
                        'ok': False,
                        'status': 'error',
                        'mensagem': erro,
                    }, status=400)
                messages.error(request, erro)
                return redirect(f"{reverse('principal')}?secao=aulas")

        aula.titulo = titulo
        aula.descricao = descricao
        aula.categoria = categoria
        aula.conteudo = conteudo
        aula.url_video = url_video
        aula.localizacao = localizacao
        aula.horario = horario

        if foto:
            aula.foto = foto
        if arquivo_video:
            aula.arquivo_video = arquivo_video

        aula.save()

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'ok': True, 'status': 'ok', 'mensagem': 'Aula atualizada.'})
        messages.success(request, 'Aula atualizada.')
        return redirect(f"{reverse('principal')}?secao=aulas")
    return redirect('principal')


@login_required(login_url='login')
def deletar_aula(request, pk):
    aula = get_object_or_404(Aula, pk=pk, usuario=request.user)
    aula.delete()
    messages.success(request, 'Aula removida.')
    return redirect('principal')


@login_required(login_url='login')
def toggle_privacidade_aula(request, pk):
    if request.method != 'POST':
        return JsonResponse({'ok': False, 'msg': 'Método inválido.'}, status=400)

    aula = get_object_or_404(Aula, pk=pk, usuario=request.user)
    aula.ativo = not aula.ativo
    aula.save()

    return JsonResponse({'ok': True, 'ativo': aula.ativo})


@login_required(login_url='login')
def toggle_privacidade_anuncio(request, id):
    if request.method != 'POST':
        return JsonResponse({'ok': False, 'msg': 'Método inválido.'}, status=400)

    anuncio = get_object_or_404(Anuncio, id=id, usuario=request.user)
    anuncio.ativo = not anuncio.ativo
    anuncio.save()

    return JsonResponse({'ok': True, 'ativo': anuncio.ativo})


@login_required(login_url='login')
def toggle_like_aula(request, pk):
    aula = get_object_or_404(Aula, pk=pk, usuario__isnull=False)
    like, created = LikeAula.objects.get_or_create(usuario=request.user, aula=aula)
    if not created:
        like.delete()
        return JsonResponse({
            'ok': True,
            'liked': False,
            'likes_count': aula.likes.count(),
        })
    return JsonResponse({
        'ok': True,
        'liked': True,
        'likes_count': aula.likes.count(),
    })


def detalhe_aula(request, pk):
    aula = get_object_or_404(
        Aula.objects.select_related('usuario', 'usuario__perfil'),
        pk=pk,
        usuario__isnull=False,
    )
    likes_count = aula.likes.count()
    user_liked = False
    if request.user.is_authenticated:
        user_liked = LikeAula.objects.filter(aula=aula, usuario=request.user).exists()
    return render(request, 'aula_detalhe.html', {
        'aula': aula,
        'youtube_embed': youtube_embed_url(aula.url_video),
        'likes_count': likes_count,
        'user_liked': user_liked,
    })


@login_required(login_url='login')
def lista_denuncias_admin(request):
    if not request.user.is_staff:
        return redirect('principal')
    denuncias = Denuncia.objects.all().order_by('-criado_em')
    return render(request, 'admin_denuncias.html', {'denuncias': denuncias})
