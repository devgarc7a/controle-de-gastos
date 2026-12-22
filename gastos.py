gastos = []

def listar_gastos(gastos):
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado.")
    else:
        numero = 1
        for gasto in gastos:
            print(f"{numero} - {gasto['data']} | {gasto['descricao']} | {gasto['categoria']} | R${gasto['valor']:.2f}")
            numero = numero + 1

while True:
    print('=== CONTROLE DE GASTOS ===')
    print('1 - Adicionar')
    print('2 - Listar')
    print('0 - Sair')

    opcao = input('Selecione uma opção: ')

    if opcao == '1':
        print('Em construção...')
    elif opcao == '2':
        listar_gastos(gastos)
    elif opcao == '0':
        print('Até logo! :)')
        break
    else:
        print('Opção Inválida, tente novamente.')