pedidos = input("Pedidos feitos (separados por vírgula): ")
lista_pedidos = [item.strip() for item in pedidos.split(",") if item.strip()]

if lista_pedidos:
    lista_pedidos.pop()

print("Pedidos finais:", lista_pedidos)
