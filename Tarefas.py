import datetime

def validar_DH(data_hora):
    try:
        formato = ("%d/%m/%Y %H:%M")
        datetime.datetime.strptime(data_hora, formato) 
        return True
    except:
        return False
    
    
def configurando_taf(nome, observacao, DataHora_termino):
    DH_cricao = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    formato = ("%d/%m/%Y %H:%M")
    termino = datetime.datetime.strptime(DataHora_termino, formato)
    tarefa = {
        "nome" : nome, 
        "descrição": observacao,
        "termino": termino,
        "adicionada": DH_cricao,
        }
    return tarefa
    
#listar taerfas em geral 
def lista_total(lista_tarefa):
    if not lista_tarefa:
        print("Nenhuma tarefa na adicionada!")
        return
        
    for i, t in enumerate(lista_tarefa, start=1):
        print(f'tarefa {i}:')
        for chave, valor in t.items():
            print(f" {chave.capitalize()}: {valor}")
        print('-'*40)
        
def lista_remover (lista_tarefas):
    if not lista_tarefas:
        print('Nenhuma tarefa presente na lista!')
    
    #mostra o nome e o numero da tarefa
    for i, tarefa in enumerate(lista_tarefas, start=1):
        print(f'Tarefa {i}: ', tarefa.get("nome"))

def  remover_tarefa(lista_tarefas):
    lista_remover(lista_tarefas)
    print('='*40)
    
    if not lista_tarefas:
        return
    
    while True:
        try:
            num = int(input('Qual o numero da tarefa que deseja remover: '))
            if 1 <= num <= len(lista_tarefas):
                tarefa_remover = lista_tarefas[num - 1]
                print(f'deseja remover a tarefa:')
                print(f'Nome: {tarefa_remover["nome"]}')
                while True:
                    opcao = int(input('1-Confirmar\n2-cancelar e refazer\n3- sair'))
                    if opcao in [1,2]:
                        if opcao == 1:
                            print(f'Tarefa {tarefa_remover["nome"]} removida')
                            lista_tarefas.remove(tarefa_remover)
                            
                        elif opcao == 2:
                               break
                        
                        elif opcao == 3:
                            return False
                        
                    else:
                        print("ERRO: opção invalida")
            else:
                print('tarefa inexestente!')   
        except:
            print("Numero invalido!")
            continue
        
def lista_tarefas02(lista_tarefas):
    
    for i,t in enumerate(lista_tarefas, start=1):
        if t["termino"] < datetime.datetime.now():
            print(f"Tarefa: {i} \033[031m~~~~ Atrasada ~~~~\033[m")
            for chave, valor in t.items():
                print(f"{chave.capitalize()}: {valor}")
        
        else:
            print(f"Tarefa: {i}")
            for chave, valor in t.items():
                print(f"{chave.capitalize()}: {valor}")
        