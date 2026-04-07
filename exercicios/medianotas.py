notas_input = input("Digite as notas dos alunos separadas por vírgula: ")

lista_notas = [float(nota.strip()) for nota in notas_input.split(",") if nota.strip()]
tupla_notas = tuple(lista_notas)

if len(tupla_notas) == 0:
    print("Nenhuma nota válida foi informada.")
else:
    media = sum(tupla_notas) / len(tupla_notas)
    print(f"Média final da turma: {media:.2f}")
