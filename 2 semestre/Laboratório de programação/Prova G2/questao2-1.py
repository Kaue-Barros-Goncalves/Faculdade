def porcoes_vendidas(codigo, vendas):
    for prato in vendas:
        if codigo in prato:
            porcoes_vendidas = prato[1]
            return f'Porções vendidas: {prato[1]}'
    return f'Prato não cadastrado'


def preco_porcao(codigo, vendas):
    for prato in vendas:
        if codigo in prato:
            porcoes_vendidas = prato[2]
            return f'Preço da porção: {prato[2]:.2f}'
    return f'Prato não cadastrado'


def faturamento_total(vendas):
    soma = 0
    for prato in vendas:
        soma += prato[1] * prato[2]
    return f'Faturamento do dia: R${soma:.2f}'


vendas = [['PF01', 32, 24.9],
          ['LA02', 18, 18.5],
          ['SO03', 0, 9.0],
          ['BE04', 45, 6.5]]


while True:
    print('===== VENDAS DO DIA =====')
    print('1 - Porções vendidas')
    print('2 - Preço da porção')
    print('3 - Faturamento')
    print('9 - Encerrar')

    opcao = input('Escolha a opção:')

    if opcao == '9':
        print('Fim do programa')
        break

    elif opcao == '1':
        codigo = input('Escreva o código do prato:').upper()
        print(porcoes_vendidas(codigo, vendas))


    elif opcao == '2':
        codigo = input('Escreva o código do prato:').upper()
        print(preco_porcao(codigo, vendas))

    elif opcao == '3':
        print(faturamento_total(vendas))

    else:
        print('Opção inexistente')
