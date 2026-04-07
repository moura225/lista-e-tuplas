convidados = ["Ana", "Pedro", "Carlos"]

print("Lista atual de convidados:", convidados)

novo_convidado = input("Digite o nome do novo convidado: ")

try:
    posicao = int(input("Digite a posição na qual deseja inserir o convidado: "))
except ValueError:
    print("Posição inválida. Usando o final da lista.")
    posicao = len(convidados)

if posicao < 0:
    posicao = 0
elif posicao > len(convidados):
    posicao = len(convidados)

convidados.insert(posicao, novo_convidado)

print("\nLista atualizada de convidados:", convidados)
