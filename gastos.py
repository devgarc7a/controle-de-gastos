gastos = [
    {"descricao": "pizza", "valor": 20.00, "categoria": "comida", "data": "22/12/2026"},
    {"descricao": "churros", "valor": 10.00, "categoria": "comida", "data": "22/12/2026"},
    {"descricao": "netflix", "valor": 25.00, "categoria": "streaming", "data": "22/12/2026"}
]

for gasto in gastos:
    print(f"{gasto['data']} | {gasto['descricao']} | {gasto['categoria']} | R${gasto['valor']:.2f}")