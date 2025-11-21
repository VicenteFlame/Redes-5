#!/usr/bin/env python3
"""
Script para probar el router default (Item 9)
"""

import socket
import sys
import time


def send_packet(router_ip, router_port, dest_ip, dest_port, message):
    """Envía un paquete UDP al router especificado"""
    packet = "{};{};{}".format(dest_ip, dest_port, message)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.sendto(packet.encode(), (router_ip, router_port))
    sock.close()
    print("Enviado: {}".format(packet))


def test_ruta_especifica():
    """
    Test 1: Verificar que rutas específicas siguen funcionando
    """
    print("=" * 70)
    print("TEST 1: Rutas específicas (no usan router default)")
    print("=" * 70)
    print()
    print("Asegúrate de tener ejecutando:")
    print("  python3 router.py 127.0.0.1 8881 rutas_R1_v5.txt")
    print("  python3 router.py 127.0.0.1 8882 rutas_R2_v5.txt")
    print("  python3 router.py 127.0.0.1 8883 rutas_R3_v5.txt")
    print("  python3 router.py 127.0.0.1 8884 rutas_R4_v5.txt")
    print("  python3 router.py 127.0.0.1 8885 rutas_R5_v5.txt")
    print("  python3 router.py 127.0.0.1 7000 rutas_DEFAULT_v5.txt")
    print()
    input("Presiona Enter cuando todos los routers estén listos...")
    print()
    
    print("Enviando paquetes a destinos dentro de la red...")
    print()
    
    send_packet('127.0.0.1', 8881, '127.0.0.1', 8882, 
               "Test 1: Mensaje normal a R2")
    time.sleep(0.5)
    
    send_packet('127.0.0.1', 8881, '127.0.0.1', 8883, 
               "Test 1: Mensaje normal a R3")
    time.sleep(0.5)
    
    send_packet('127.0.0.1', 8881, '127.0.0.1', 8885, 
               "Test 1: Mensaje normal a R5")
    time.sleep(0.5)
    
    print()
    print("Verifica que:")
    print("  - Los mensajes llegan a R2, R3, R5")
    print("  - El router default (puerto 7000) NO recibe nada")
    print()


def test_paquetes_fuera_red():
    """
    Test 2: Paquetes fuera de la red van al router default
    """
    print("=" * 70)
    print("TEST 2: Paquetes fuera de la red (usan router default)")
    print("=" * 70)
    print()
    print("Asegúrate de tener todos los routers ejecutándose (incluyendo default)")
    print()
    input("Presiona Enter para continuar...")
    print()
    
    print("Enviando paquetes a puertos fuera de la red...")
    print()
    
    # Paquetes desde R1 a puertos que no existen en la red
    send_packet('127.0.0.1', 8881, '127.0.0.1', 9999, 
               "Test 2: Desde R1 al exterior - puerto 9999")
    time.sleep(0.5)
    
    send_packet('127.0.0.1', 8881, '127.0.0.1', 10000, 
               "Test 2: Desde R1 al exterior - puerto 10000")
    time.sleep(0.5)
    
    send_packet('127.0.0.1', 8881, '127.0.0.1', 6000, 
               "Test 2: Desde R1 al exterior - puerto 6000")
    time.sleep(0.5)
    
    print()
    print("Verifica que:")
    print("  - R1 muestra: 'redirigiendo paquete ... hacia 127.0.0.1:7000'")
    print("  - Router default recibe y muestra los 3 mensajes")
    print()


def test_multiples_routers_a_default():
    """
    Test 3: Todos los routers pueden enviar al default
    """
    print("=" * 70)
    print("TEST 3: Múltiples routers enviando al default")
    print("=" * 70)
    print()
    print("Asegúrate de tener todos los routers ejecutándose")
    print()
    input("Presiona Enter para continuar...")
    print()
    
    print("Enviando desde diferentes routers al default...")
    print()
    
    # Desde R2
    send_packet('127.0.0.1', 8882, '127.0.0.1', 10000, 
               "Test 3: Desde R2 al exterior")
    time.sleep(0.5)
    
    # Desde R3
    send_packet('127.0.0.1', 8883, '127.0.0.1', 6000, 
               "Test 3: Desde R3 al exterior")
    time.sleep(0.5)
    
    # Desde R4
    send_packet('127.0.0.1', 8884, '127.0.0.1', 5000, 
               "Test 3: Desde R4 al exterior")
    time.sleep(0.5)
    
    # Desde R5
    send_packet('127.0.0.1', 8885, '127.0.0.1', 12000, 
               "Test 3: Desde R5 al exterior")
    time.sleep(0.5)
    
    print()
    print("Verifica que:")
    print("  - Cada router reenvía su paquete a 127.0.0.1:7000")
    print("  - El router default recibe y muestra los 4 mensajes")
    print()


def test_mixto():
    """
    Test 4: Mezcla de paquetes dentro y fuera de la red
    """
    print("=" * 70)
    print("TEST 4: Paquetes mixtos (dentro y fuera de la red)")
    print("=" * 70)
    print()
    print("Asegúrate de tener todos los routers ejecutándose")
    print()
    input("Presiona Enter para continuar...")
    print()
    
    print("Enviando paquetes alternados...")
    print()
    
    packets = [
        (8882, "Normal - a R2"),
        (9000, "Fuera - al default"),
        (8883, "Normal - a R3"),
        (11000, "Fuera - al default"),
        (8884, "Normal - a R4"),
        (7500, "Fuera - al default"),
    ]
    
    for port, message in packets:
        send_packet('127.0.0.1', 8881, '127.0.0.1', port, 
                   "Test 4: {}".format(message))
        time.sleep(0.5)
    
    print()
    print("Verifica que:")
    print("  - Paquetes a 8882, 8883, 8884 llegan a sus destinos normales")
    print("  - Paquetes a 9000, 11000, 7500 van al router default")
    print("  - El sistema distingue correctamente entre ambos tipos")
    print()


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 test_router_default.py <test_number>")
        print()
        print("Tests disponibles:")
        print("  1 - Verificar rutas específicas siguen funcionando")
        print("  2 - Paquetes fuera de la red van al router default")
        print("  3 - Todos los routers pueden enviar al default")
        print("  4 - Paquetes mixtos (dentro y fuera de la red)")
        print()
        print("Ejemplo:")
        print("  python3 test_router_default.py 1")
        sys.exit(1)
    
    test_num = int(sys.argv[1])
    
    if test_num == 1:
        test_ruta_especifica()
    elif test_num == 2:
        test_paquetes_fuera_red()
    elif test_num == 3:
        test_multiples_routers_a_default()
    elif test_num == 4:
        test_mixto()
    else:
        print("Test no válido. Usa 1, 2, 3 o 4.")
        sys.exit(1)


if __name__ == "__main__":
    main()

