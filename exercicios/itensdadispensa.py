# Lista de tuplas com os itens da despensa
despensa = [
    ("arroz", "grão"),
    ("feijão", "grão"),
    ("açúcar", "condimento"),
    ("sal", "condimento"),
    ("óleo", "condimento"),
]

# Pergunta ao usuário
item = input("Digite o item que você quer verificar: ").lower()

# Verifica se o item está na lista
# Usamos uma compreensão de lista para extrair apenas os nomes
nomes_itens = [nome for (nome, categoria) in despensa]

if item in nomes_itens:
    print(f"O item '{item}' já está na despensa.")
else:
    print(f"O item '{item}' não está na despensa. Precisa ser comprado.")
