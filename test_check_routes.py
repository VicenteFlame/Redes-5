"""
Test para la función check_routes (Item 5)
Basado en el Ejemplo 2 del guide.txt
"""

from router import check_routes

print("Test Item 5: check_routes")
print("=" * 70)
print()

# Ejemplo 2: R1 <----> R2 <----> R3
print("EJEMPLO 2: Red de 3 routers")
print("Topología: R1 (8881) <----> R2 (8882) <----> R3 (8883)")
print("-" * 70)
print()

# Test 1: R1 consultando ruta para llegar a R2
print("Test 1: R1 buscando ruta a R2 (127.0.0.1:8882)")
result = check_routes('rutas_R1_v2.txt', ('127.0.0.1', 8882))
print("Resultado: {}".format(result))
print("Esperado: ('127.0.0.1', 8882)")
print("Correcto: {}".format(result == ('127.0.0.1', 8882)))
print()

# Test 2: R1 consultando ruta para llegar a R3
print("Test 2: R1 buscando ruta a R3 (127.0.0.1:8883)")
result = check_routes('rutas_R1_v2.txt', ('127.0.0.1', 8883))
print("Resultado: {}".format(result))
print("Esperado: ('127.0.0.1', 8882) - debe pasar por R2")
print("Correcto: {}".format(result == ('127.0.0.1', 8882)))
print()

# Test 3: R2 consultando ruta para llegar a R1
print("Test 3: R2 buscando ruta a R1 (127.0.0.1:8881)")
result = check_routes('rutas_R2_v2.txt', ('127.0.0.1', 8881))
print("Resultado: {}".format(result))
print("Esperado: ('127.0.0.1', 8881)")
print("Correcto: {}".format(result == ('127.0.0.1', 8881)))
print()

# Test 4: R2 consultando ruta para llegar a R3
print("Test 4: R2 buscando ruta a R3 (127.0.0.1:8883)")
result = check_routes('rutas_R2_v2.txt', ('127.0.0.1', 8883))
print("Resultado: {}".format(result))
print("Esperado: ('127.0.0.1', 8883)")
print("Correcto: {}".format(result == ('127.0.0.1', 8883)))
print()

# Test 5: R3 consultando ruta para llegar a R1
print("Test 5: R3 buscando ruta a R1 (127.0.0.1:8881)")
result = check_routes('rutas_R3_v2.txt', ('127.0.0.1', 8881))
print("Resultado: {}".format(result))
print("Esperado: ('127.0.0.1', 8882) - debe pasar por R2")
print("Correcto: {}".format(result == ('127.0.0.1', 8882)))
print()

# Test 6: R3 consultando ruta para llegar a R2
print("Test 6: R3 buscando ruta a R2 (127.0.0.1:8882)")
result = check_routes('rutas_R3_v2.txt', ('127.0.0.1', 8882))
print("Resultado: {}".format(result))
print("Esperado: ('127.0.0.1', 8882)")
print("Correcto: {}".format(result == ('127.0.0.1', 8882)))
print()

# Test 7: Paquete fuera de la red (puerto inexistente)
print("Test 7: R1 buscando ruta a puerto inexistente (127.0.0.1:8884)")
result = check_routes('rutas_R1_v2.txt', ('127.0.0.1', 8884))
print("Resultado: {}".format(result))
print("Esperado: None (no hay ruta)")
print("Correcto: {}".format(result is None))
print()

# Test 8: Paquete fuera de la red desde R2
print("Test 8: R2 buscando ruta a puerto inexistente (127.0.0.1:9999)")
result = check_routes('rutas_R2_v2.txt', ('127.0.0.1', 9999))
print("Resultado: {}".format(result))
print("Esperado: None (no hay ruta)")
print("Correcto: {}".format(result is None))
print()

print("=" * 70)
print("Todos los tests deberían mostrar 'Correcto: True'")

