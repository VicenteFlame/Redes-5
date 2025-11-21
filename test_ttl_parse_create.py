"""
Test para las funciones parse_packet y create_packet con TTL (Parte 2 - Item 1)
"""

from router import parse_packet, create_packet

# Test según el ejemplo del enunciado (con coma en lugar de punto y coma)
print("Test Parte 2 - Item 1: parse_packet y create_packet con TTL")
print("=" * 70)
print()

# Test con el formato del enunciado (nota: usa punto y coma como delimitador)
IP_packet_v1 = "127.0.0.1;8881;4;hola".encode()

parsed_IP_packet = parse_packet(IP_packet_v1)

IP_packet_v2_str = create_packet(parsed_IP_packet)

IP_packet_v2 = IP_packet_v2_str.encode()

print("IP_packet_v1: {}".format(IP_packet_v1))
print("Parsed packet: {}".format(parsed_IP_packet))
print("IP_packet_v2: {}".format(IP_packet_v2))
print()
print("IP_packet_v1 == IP_packet_v2 ? {}".format(IP_packet_v1 == IP_packet_v2))
print()

# Tests adicionales
print("Tests adicionales:")
print("-" * 70)

# Test con TTL diferente
test2 = "127.0.0.1;8882;10;Mensaje con TTL 10".encode()
parsed2 = parse_packet(test2)
recreated2 = create_packet(parsed2).encode()
print("Test 2 - TTL 10: {}".format(test2 == recreated2))
print("  TTL extraído: {}".format(parsed2['ttl']))

# Test con TTL = 1
test3 = "127.0.0.1;8883;1;Último salto".encode()
parsed3 = parse_packet(test3)
recreated3 = create_packet(parsed3).encode()
print("Test 3 - TTL 1: {}".format(test3 == recreated3))
print("  TTL extraído: {}".format(parsed3['ttl']))

# Test con TTL = 255 (máximo)
test4 = "127.0.0.1;8884;255;TTL máximo".encode()
parsed4 = parse_packet(test4)
recreated4 = create_packet(parsed4).encode()
print("Test 4 - TTL 255: {}".format(test4 == recreated4))
print("  TTL extraído: {}".format(parsed4['ttl']))

# Test con mensaje que contiene punto y coma
test5 = "127.0.0.1;8885;5;Mensaje con; punto y coma".encode()
parsed5 = parse_packet(test5)
recreated5 = create_packet(parsed5).encode()
print("Test 5 - Mensaje con punto y coma: {}".format(test5 == recreated5))
print("  Mensaje extraído: {}".format(parsed5['data']))

print()
print("Todos los tests deberían mostrar True")
print()
print("Verificación de estructura del paquete parseado:")
print("  - dest_ip: {}".format(parsed_IP_packet['dest_ip']))
print("  - dest_port: {}".format(parsed_IP_packet['dest_port']))
print("  - ttl: {}".format(parsed_IP_packet['ttl']))
print("  - data: {}".format(parsed_IP_packet['data']))

