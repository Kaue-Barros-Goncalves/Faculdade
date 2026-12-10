with open('contas.txt', 'r', encoding = 'utf - 8') as arq1:
    for linha in arq1.readlines():
        numero, nome, cpf, tipo = linha.split(';')
        nome = nome.strip().lower().title()
        cpf = cpf.replace('.', '').replace('-', '')
        if len(cpf) < 11:
            cpf = 'CPF inválido!'
        tipo = tipo[0].upper()

        with open('contas_formatadas.txt', 'a', encoding = 'utf - 8') as arq2:
            arq2.write(f'{numero}-{tipo};{nome};{cpf}\n')
