def registrar_pedidos (direccion = "Centro",**dato_cliente):
    
    pedido = {
        "direccion": direccion,
        "cliente": dato_cliente
    }
    return pedido

pedido1 = registrar_pedidos(
    "marbella",
    nombre="Daniela",
    telefono="3052041154"
)
print(pedido1)