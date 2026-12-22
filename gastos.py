gastos = []

def listar_gastos(gastos):
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado.")
    else:
        numero = 1
        for gasto in gastos:
            print(f"{numero} - {gasto['data']} | {gasto['descricao']} | {gasto['categoria']} | R${gasto['valor']:.2f}")
            numero = numero + 1

def adicionar_gasto(gastos):
    descricao = input("Descrição: ")
    valor = float(input("Valor: "))
    categoria = input("Categoria: ")
    data = input("Data: ")

    gasto = {"descricao": descricao, "valor": valor, "categoria": categoria, "data": data}
    gastos.append(gasto)
    print("Gasto adicionado!")

def calcular_total(gastos):
    total = 0
    for gasto in gastos:
        total = total + gasto["valor"]
    return total

def maior_gasto(gastos):
    campeao = gastos[0]
    for gasto in gastos:
        if gasto["valor"] > campeao["valor"] :
            campeao = gasto
    return campeao

while True:
    print('=== CONTROLE DE GASTOS ===')
    print('1 - Adicionar')
    print('2 - Listar')
    print('3 - Total Geral')
    print('4 - Maior Gasto')
    print('0 - Sair')

    opcao = input('Selecione uma opção: ')

    if opcao == '1':
        adicionar_gasto(gastos)
    elif opcao == '2':
        listar_gastos(gastos)
    elif opcao == '3':
        total_geral = calcular_total(gastos)
        print(f'Total gasto: R${total_geral:.2f}')
    elif opcao == '4':
        if len(gastos) == 0:
            print('Nenhum gasto cadastrado.')
        else:
            maior = maior_gasto(gastos)
            print(f"Maior gasto: {maior['descricao']} | R${maior['valor']:.2f}")
    elif opcao == '0':
        print('Até logo! :)')
        break
    else:
        print('Opção Inválida, tente novamente.')