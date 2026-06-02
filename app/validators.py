from django.core.exceptions import ValidationError
import re

def validar_tamanho_video(arquivo):
    limite = 1024 * 1024 * 1024

    if arquivo.size > limite:
        raise ValidationError(
            'O vídeo deve ter no máximo 1GB.'
        )

DDD_VALIDOS = {
    '11', '12', '13', '14', '15', '16', '17', '18', '19',
    '21', '22', '24', '27', '28',
    '31', '32', '33', '34', '35', '37', '38',
    '41', '42', '43', '44', '45', '46',
    '47', '48', '49',
    '51', '53', '54', '55',
    '61', '62', '64', '63',
    '65', '66', '67',
    '68', '69',
    '71', '73', '74', '75', '77',
    '79',
    '81', '87',
    '82',
    '83',
    '84',
    '85',
    '86',
    '88',
    '89',
    '91', '93', '94',
    '92', '97',
    '95',
    '96',
    '98', '99'
}


def validar_telefone(valor):
    if not valor or valor.strip() == '':
        return

    telefone = re.sub(r'\D', '', valor)

    if len(telefone) != 11:
        raise ValidationError(
            'Telefone deve conter 11 dígitos.'
        )

    ddd = telefone[:2]

    if ddd not in DDD_VALIDOS:
        raise ValidationError(
            'DDD inválido.'
        )

    if telefone[2] != '9':
        raise ValidationError(
            'Celular deve começar com 9.'
        )

    if telefone == telefone[0] * 11:
        raise ValidationError(
            'Telefone inválido.'
        )

def formatar_telefone(valor):
    if not valor:
        return ''

    telefone = re.sub(r'\D', '', valor)

    if len(telefone) != 11:
        return valor

    return (
        f'({telefone[:2]}) '
        f'{telefone[2:7]}-{telefone[7:]}'
    )


def limpar_telefone(valor):
    if not valor:
        return ''

    return re.sub(r'\D', '', valor)