from tienda.dominio.pedidos import registrar
from tienda.infraestructura.memoria import listar

registrar(54132, 46.62)
registrar(54133, 299.4)

for pedido in listar():
    print(pedido["id"], pedido["importe"])
