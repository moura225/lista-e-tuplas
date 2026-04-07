classificacao = ["Ana", "Carlos", "Pedro"]

nome_errado = input("Digite o nome incorreto: ")
nome_correto = input("Digite o nome correto: ")

if nome_errado in classificacao:
    indice = classificacao.index(nome_errado)
    classificacao[indice] = nome_correto
    print(f"\nO nome {nome_errado} foi substituído por {nome_correto}.")
else:
    print(f"\nO nome {nome_errado} não foi encontrado na classificação.")

print("Lista atualizada:", classificacao)
