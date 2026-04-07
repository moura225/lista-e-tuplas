estoque1 = input("Produtos do estoque 1 (separados por vírgula): ")
estoque2 = input("Produtos do estoque 2 (separados por vírgula): ")

produtos1 = tuple(item.strip() for item in estoque1.split(",") if item.strip())
produtos2 = tuple(item.strip() for item in estoque2.split(",") if item.strip())

estoque_combinado = produtos1 + produtos2

print("\nEstoque combinado:")
print(estoque_combinado)
