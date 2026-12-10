def inscricao_valida(linha):
    nome_completo = linha.strip().split(' ')
    if len(nome_completo) >= 2:
        return True
    return False


def nome_lista(linha):
    nome_completo = linha.strip().split(' ')
    nome = nome_completo[0].capitalize()
    sobrenome = nome_completo[-1].capitalize()
    return f'{sobrenome}, {nome}'


def criar_login(linha):
    nome_completo = linha.strip().split(' ')
    nome = nome_completo[0].lower()
    sobrenome = nome_completo[-1].lower()
    return f'{nome[0].lower()}{sobrenome}@ventonorte.org'


def sigla(linha):
    nome_completo = linha.strip().split(' ')
    sigla_lista = []
    for i in nome_completo:
        sigla_lista.append(i[0].upper())
    sigla = f'{'.'.join(sigla_lista)}.'
    return sigla

