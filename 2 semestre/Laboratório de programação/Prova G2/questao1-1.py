import biblioteca_clube as b

with open('atletas.txt', 'w', encoding = 'utf - 8') as arq:
    arq.write('  rafael lima  \n')
    arq.write('FERNANDA ALVES TEIXEIRA\n')
    arq.write('Gustavo\n')
    arq.write('juliana pereira de castro\n')
    arq.write('thiago mendes\n')
    arq.write('helena\n')

with open('atletas.txt', 'r', encoding = 'utf - 8') as arq:
    inscritos = 0
    recusados = 0
    
    for linha in arq.readlines():
        if b.inscricao_valida(linha):
            print(f'{b.nome_lista(linha)} -> {b.criar_login(linha)} -> {b.sigla(linha)}')
            inscritos += 1
            
        else:
            print(f'Inscrição recusada: {linha.strip()}')
            recusados += 1

    print(f'Total de inscritos: {inscritos} | Total de recusados: {recusados}')
