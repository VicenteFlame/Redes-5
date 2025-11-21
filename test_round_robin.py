#!/usr/bin/env python3
"""
Script para probar round-robin enviando múltiples paquetes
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


def test_round_robin_simple():
    """
    Test 1: Enviar múltiples paquetes de R1 a R5
    Verificar que R2 alterna entre rutas
    """
    print("=" * 70)
    print("TEST 1: Round-robin simple (R1 a R5)")
    print("=" * 70)
    print()
    print("Asegúrate de tener ejecutando:")
    print("  python3 router.py 127.0.0.1 8881 rutas_R1_v3.txt")
    print("  python3 router.py 127.0.0.1 8882 rutas_R2_v3.txt")
    print("  python3 router.py 127.0.0.1 8883 rutas_R3_v3.txt")
    print("  python3 router.py 127.0.0.1 8884 rutas_R4_v3.txt")
    print("  python3 router.py 127.0.0.1 8885 rutas_R5_v3.txt")
    print()
    input("Presiona Enter cuando todos los routers estén listos...")
    print()
    
    # Enviar 6 paquetes para ver el patrón de alternancia
    for i in range(1, 7):
        send_packet('127.0.0.1', 8881, '127.0.0.1', 8885, 
                   "Paquete {} de R1 a R5".format(i))
        time.sleep(0.5)  # Pequeña pausa para facilitar lectura
    
    print()
    print("Revisa el terminal de R2. Deberías ver que alterna entre:")
    print("  - hacia 127.0.0.1:8883")
    print("  - hacia 127.0.0.1:8884")
    print("en un patrón: 8883, 8884, 8883, 8884, 8883, 8884")
    print()


def test_round_robin_areas():
    """
    Test 2: Enviar paquetes intercalados a diferentes áreas
    Verificar que cada área mantiene su propio round-robin
    """
    print("=" * 70)
    print("TEST 2: Round-robin con múltiples áreas (con R0 y R6)")
    print("=" * 70)
    print()
    print("Asegúrate de tener ejecutando:")
    print("  python3 router.py 127.0.0.1 8880 rutas_R0_v4.txt")
    print("  python3 router.py 127.0.0.1 8881 rutas_R1_v4.txt")
    print("  python3 router.py 127.0.0.1 8882 rutas_R2_v4.txt")
    print("  python3 router.py 127.0.0.1 8883 rutas_R3_v4.txt")
    print("  python3 router.py 127.0.0.1 8884 rutas_R4_v4.txt")
    print("  python3 router.py 127.0.0.1 8885 rutas_R5_v4.txt")
    print("  python3 router.py 127.0.0.1 8886 rutas_R6_v4.txt")
    print()
    input("Presiona Enter cuando todos los routers estén listos...")
    print()
    
    # Intercalar mensajes entre dos áreas diferentes
    messages = [
        (8880, "Área A - Mensaje 1 a R0"),  # Área A (8880-8881)
        (8883, "Área B - Mensaje 1 a R3"),  # Área B (8883-8886)
        (8881, "Área A - Mensaje 2 a R1"),  # Área A
        (8884, "Área B - Mensaje 2 a R4"),  # Área B
        (8880, "Área A - Mensaje 3 a R0"),  # Área A
        (8885, "Área B - Mensaje 3 a R5"),  # Área B
        (8881, "Área A - Mensaje 4 a R1"),  # Área A
        (8886, "Área B - Mensaje 4 a R6"),  # Área B
    ]
    
    print("Enviando paquetes intercalados entre dos áreas...\n")
    for dest_port, message in messages:
        send_packet('127.0.0.1', 8882, '127.0.0.1', dest_port, message)
        time.sleep(0.5)
    
    print()
    print("Revisa el terminal de R2. Deberías ver:")
    print()
    print("Para Área A (destinos 8880-8881):")
    print("  Mensaje 1: hacia 127.0.0.1:8880")
    print("  Mensaje 2: hacia 127.0.0.1:8881")
    print("  Mensaje 3: hacia 127.0.0.1:8880")
    print("  Mensaje 4: hacia 127.0.0.1:8881")
    print()
    print("Para Área B (destinos 8883-8886):")
    print("  Mensaje 1: hacia 127.0.0.1:8883")
    print("  Mensaje 2: hacia 127.0.0.1:8884")
    print("  Mensaje 3: hacia 127.0.0.1:8883")
    print("  Mensaje 4: hacia 127.0.0.1:8884")
    print()
    print("Esto demuestra que cada área mantiene su propio contador de")
    print("round-robin independiente.")
    print()


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 test_round_robin.py <test_number>")
        print()
        print("Tests disponibles:")
        print("  1 - Test simple de round-robin (R1 a R5)")
        print("  2 - Test de múltiples áreas (con R0 y R6)")
        print()
        print("Ejemplo:")
        print("  python3 test_round_robin.py 1")
        sys.exit(1)
    
    test_num = int(sys.argv[1])
    
    if test_num == 1:
        test_round_robin_simple()
    elif test_num == 2:
        test_round_robin_areas()
    else:
        print("Test no válido. Usa 1 o 2.")
        sys.exit(1)


if __name__ == "__main__":
    main()

