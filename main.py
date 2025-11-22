from Tarefas import lista_total, validar_DH, configurando_taf, remover_tarefa, lista_tarefas02
lista_tarefas = []

print(f"\033[1;34;47m{"="*15} Gerenciador de Tarefa {"="*15}\033[m")
while True:
    print('\033[1;34mMENU:\033[m')
    print('1 -', 'Adicionar Tarefa')
    print('2 -', 'Remover Tarefa')
    print('3 -', 'Lista de tarefas')
    print('4 -', 'Sair')
     
    try: 
        opcao = int(input('\033[1;30mEscolha uma das opção: \033[m'))
    except:
        print("ERRO: Digite um numero! ")
        continue

    print('='*50)

    if opcao in [1,2,3,4]:
        if opcao == 1:
            while True:
                #recebendo dados da tarefa
                nome = str(input('Qual o nome da tarefa: '))
                descricao = str(input('Descrição da tarefa: '))
                data = input('Data do termino(dd/mm/aaaa): ')
                hora = input('Hora do termino(HH:mm): ')
                print('='*50)

                #validando data/hora
                DataHora_termino = data + " " + hora
                if validar_DH(DataHora_termino):
                    #confirmando tarefa
                    print(f"Terefa: {nome}\nDescrição: {descricao}\nData do termino: {DataHora_termino}")
                    print('='*50)
                    try:
                        resposta = int(input('1- Confirmar e adicionar\n2- Refazer\n'))
                    except:
                        print('ERRO: Digite um numero valido!')
                        continue

                    if resposta in [1,2]:
                        # adicionando tarefa a lista
                        if resposta == 1:
                            lista_tarefas.append(configurando_taf(nome, descricao, DataHora_termino))
                            print('\033[032mTarefa adicionada...\033[m')
                            try:
                                sair_continuar = int(input('Deixa continuar adicionando?\n1- Continuar\n2- Sair \n'))
                            except:
                                print('ERRO: Digite um numero valido')
                            if sair_continuar == 1:
                                continue
                            elif sair_continuar == 2:
                                break
                            else:
                                print('ERRO: Opção invalida')
                        elif resposta == 2:
                            continue
                    else:
                        print('ERRO: DESCONHECIDO')
                else:
                    print('erro')    

        elif opcao == 2:
            remover_tarefa(lista_tarefas)
            
        elif opcao == 3:
            lista_tarefas02(lista_tarefas)
        
        elif opcao == 4:
            print('Progama encerrado')
            break