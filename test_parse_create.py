"""
Test para las funciones parse_packet y create_packet (Item 4)
"""

from router import parse_packet, create_packet

# Test según el ejemplo del enunciado
IP_packet_v1 = "127.0.0.1;8881;hola".encode()

parsed_IP_packet = parse_packet(IP_packet_v1)

IP_packet_v2_str = create_packet(parsed_IP_packet)

IP_packet_v2 = IP_packet_v2_str.encode()

print("Test Item 4: parse_packet y create_packet")
print("=" * 50)
print("IP_packet_v1: {}".format(IP_packet_v1))
print("Parsed packet: {}".format(parsed_IP_packet))
print("IP_packet_v2: {}".format(IP_packet_v2))
print()
print("IP_packet_v1 == IP_packet_v2 ? {}".format(IP_packet_v1 == IP_packet_v2))
print()

# Tests adicionales
print("Tests adicionales:")
print("-" * 50)

# Test con mensaje más largo
test2 = "127.0.0.1;8882;Este es un mensaje más largo con espacios".encode()
parsed2 = parse_packet(test2)
recreated2 = create_packet(parsed2).encode()
print("Test 2 - Mensaje largo: {}".format(test2 == recreated2))

# Test con caracteres especiales en el mensaje
test3 = "127.0.0.1;8883;Mensaje con; punto y coma".encode()
parsed3 = parse_packet(test3)
recreated3 = create_packet(parsed3).encode()
print("Test 3 - Punto y coma en mensaje: {}".format(test3 == recreated3))

print()
print("Todos los tests deberían mostrar True")

