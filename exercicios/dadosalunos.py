aluno_input = input("Digite os dados do aluno no formato Nome, Idade, Nota separados por vírgula: ")

campos = [item.strip() for item in aluno_input.split(",") if item.strip()]

if len(campos) != 3:
    print("Entrada inválida. Informe Nome, Idade e Nota separados por vírgula.")
else:
    nome, idade, nota = tuple(campos)
    dados_aluno = [nome, idade, nota]

    print("\nRelatório do aluno:")
    print(f"Aluno: {dados_aluno[0]}")
    print(f"Idade: {dados_aluno[1]}")
    print(f"Nota: {dados_aluno[2]}")
