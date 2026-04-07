voluntarios = []

while True:
    nome = input("Digite o nome do voluntário (ou 'sair' para encerrar): ")
    if nome.strip().lower() == 'sair':
        break

    if nome.strip():
        voluntarios.append(nome.strip())

print("\nVoluntários cadastrados:")
for voluntario in voluntarios:
    print(f"- {voluntario}")
