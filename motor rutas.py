def calcular_ruta(*zonas):
   
   total_km= 0
   punto_actual="centro"

   for zona in zonas:
      distancia = abs(distancias[zona] - distancias[punto_actual])
      total_km += distancia
      punto_actual = zona

    return total_km

print("km 1 pedido":,calcular_ruta("marbella"))
print("km 2 pedidos:",calcular_ruta("marbella","torices"))


