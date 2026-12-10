with open('saldos2.txt', 'w', encoding = 'utf - 8') as arq_saldos2:
    
    with open('saldos.txt', 'r', encoding = 'utf - 8') as arq_saldos:
        
        #Colocando em um dicionário
        contas = {}
        for linha in arq_saldos.readlines():
            conta, valor = linha.strip().split(';')
            valor = float(valor)
            contas.update({conta:valor})
            
        with open('operacoes.txt', 'r', encoding = 'utf - 8') as arq_operacoes:
            
            #Separando os elementos
            for linha in arq_operacoes.readlines():
                partes = linha.strip().split(';')
                
                if len(partes) < 4:
                    conta = partes[0]
                    operacao = partes[1]
                    valor = float(partes[2])

                else:
                    conta = partes[0]
                    operacao = partes[1]
                    valor = float(partes[2])
                    conta_recebe = partes[3]
                    
                #Depósito
                if 'DEPOSITO' in linha:
                    if conta in contas:
                        contas[conta] += valor
                        
                    else:
                        contas.update({conta:valor})
                        
                #Saque
                if 'SAQUE' in linha:
                    if conta in contas:
                        contas[conta] -= valor
                        

                #Transferência
                if 'TRANSFERENCIA' in linha:
                    if conta in contas and conta_recebe in contas:
                        contas[conta] -= valor
                        contas[conta_recebe] += valor

                    else:
                        contas.update({conta_recebe:0})
                        contas[conta] -= valor
                        contas[conta_recebe] += valor
                        
    #Guardando no saldo2.txt
    for conta, valor in contas.items():
        arq_saldos2.write(f'{conta};{valor:.2f}\n')
