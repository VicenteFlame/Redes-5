import socket
import sys

# Variable global para mantener el estado de round-robin
# Estructura: {destination_key: index}
# destination_key es una tupla (dest_ip, port_start, port_end)
round_robin_state = {}


def parse_packet(IP_packet):
    """
    Extrae los headers y datos del paquete IP recibido.
    
    Args:
        IP_packet: Paquete en bytes con formato: IP;Puerto;TTL;mensaje
    
    Returns:
        Diccionario con las siguientes claves:
        - 'dest_ip': IP de destino (string)
        - 'dest_port': Puerto de destino (int)
        - 'ttl': Time To Live (int)
        - 'data': Mensaje/datos (string)
    """
    # Decodificar el paquete de bytes a string
    packet_str = IP_packet.decode()
    
    # Dividir por ';' máximo en 4 partes
    parts = packet_str.split(';', 3)
    
    if len(parts) != 4:
        raise ValueError("Formato de paquete inválido")
    
    parsed_packet = {
        'dest_ip': parts[0],
        'dest_port': int(parts[1]),
        'ttl': int(parts[2]),
        'data': parts[3]
    }
    
    return parsed_packet


def create_packet(parsed_IP_packet):
    """
    Crea un paquete IP en formato string a partir de la estructura parseada.
    
    Args:
        parsed_IP_packet: Diccionario con claves 'dest_ip', 'dest_port', 'ttl', 'data'
    
    Returns:
        String con formato: IP;Puerto;TTL;mensaje
    """
    packet_str = "{};{};{};{}".format(
        parsed_IP_packet['dest_ip'],
        parsed_IP_packet['dest_port'],
        parsed_IP_packet['ttl'],
        parsed_IP_packet['data']
    )
    
    return packet_str


def check_routes(routes_file_name, destination_address):
    """
    Revisa la tabla de rutas para encontrar el siguiente salto.
    Implementa round-robin cuando hay múltiples rutas posibles.
    
    Args:
        routes_file_name: Nombre del archivo que contiene la tabla de rutas
        destination_address: Tupla (IP, puerto) de destino
    
    Returns:
        Tupla (next_hop_IP, next_hop_puerto) del siguiente salto, o None si no hay ruta
    """
    global round_robin_state
    
    dest_ip, dest_port = destination_address
    
    try:
        # Primero, recolectar todas las rutas que coinciden con el destino
        matching_routes = []
        
        with open(routes_file_name, 'r') as f:
            for line in f:
                line = line.strip()
                # Ignorar líneas vacías y comentarios
                if line and not line.startswith('#'):
                    parts = line.split()
                    if len(parts) == 5:
                        route_ip = parts[0]
                        port_start = int(parts[1])
                        port_end = int(parts[2])
                        gateway_ip = parts[3]
                        gateway_port = int(parts[4])
                        
                        # Verificar si el destino coincide con esta ruta
                        if route_ip == dest_ip and port_start <= dest_port <= port_end:
                            matching_routes.append({
                                'route_ip': route_ip,
                                'port_start': port_start,
                                'port_end': port_end,
                                'gateway_ip': gateway_ip,
                                'gateway_port': gateway_port
                            })
        
        # Si no hay rutas, retornar None
        if len(matching_routes) == 0:
            return None
        
        # Si solo hay una ruta, retornarla directamente
        if len(matching_routes) == 1:
            return (matching_routes[0]['gateway_ip'], matching_routes[0]['gateway_port'])
        
        # Si hay múltiples rutas, usar round-robin
        # La clave para identificar el área de red es (dest_ip, port_start, port_end)
        # de la primera ruta que coincidió (todas deberían tener el mismo rango)
        destination_key = (matching_routes[0]['route_ip'], 
                          matching_routes[0]['port_start'], 
                          matching_routes[0]['port_end'])
        
        # Obtener el índice actual de round-robin para esta área de red
        if destination_key not in round_robin_state:
            round_robin_state[destination_key] = 0
        
        # Obtener la ruta usando round-robin
        current_index = round_robin_state[destination_key]
        selected_route = matching_routes[current_index]
        
        # Actualizar el índice para la próxima vez (circular)
        round_robin_state[destination_key] = (current_index + 1) % len(matching_routes)
        
        return (selected_route['gateway_ip'], selected_route['gateway_port'])
    
    except FileNotFoundError:
        print("Error: No se encontró el archivo de rutas '{}'".format(routes_file_name))
        return None


def main():
    # Verificar que se recibieron los 3 argumentos necesarios
    if len(sys.argv) != 4:
        print("Uso: python3 router.py <router_IP> <router_puerto> <router_rutas.txt>")
        sys.exit(1)
    
    # Obtener parámetros de línea de comandos
    router_ip = sys.argv[1]
    router_port = int(sys.argv[2])
    routes_file = sys.argv[3]
    
    # Mostrar información del router
    print("=== Iniciando Router ===")
    print("IP: {}".format(router_ip))
    print("Puerto: {}".format(router_port))
    print("Tabla de rutas: {}".format(routes_file))
    print()
    
    # Crear socket UDP (no orientado a conexión)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    # Vincular el socket al par (IP, puerto)
    try:
        sock.bind((router_ip, router_port))
        print("Router escuchando en {}:{}".format(router_ip, router_port))
        print("Esperando paquetes...\n")
    except Exception as e:
        print("Error al vincular el socket: {}".format(e))
        sys.exit(1)
    
    # Escuchar de forma bloqueante
    while True:
        try:
            # Recibir datos de forma bloqueante
            data, addr = sock.recvfrom(4096)
            
            # Parsear el paquete
            parsed_packet = parse_packet(data)
            dest_ip = parsed_packet['dest_ip']
            dest_port = parsed_packet['dest_port']
            ttl = parsed_packet['ttl']
            message = parsed_packet['data']
            
            paquete_ip = "{}:{}:{}:{}".format(dest_ip, dest_port, ttl, message)
            destination_address = "{}:{}".format(dest_ip, dest_port)
            
            # Verificar si TTL es 0 o menor
            if ttl <= 0:
                print("Se recibio paquete {} con TTL 0".format(paquete_ip))
                continue
            
            # Verificar si el paquete es para este router
            if dest_ip == router_ip and dest_port == router_port:
                # El paquete es para este router, imprimir solo el contenido (sin headers)
                print(message)
            else:
                # El paquete no es para este router, buscar ruta
                next_hop = check_routes(routes_file, (dest_ip, dest_port))
                
                if next_hop:
                    next_hop_ip, next_hop_port = next_hop
                    direccion_router_actual = "{}:{}".format(router_ip, router_port)
                    direccion_next_hop = "{}:{}".format(next_hop_ip, next_hop_port)
                    
                    # Imprimir mensaje de redirección
                    print("redirigiendo paquete {} con destino final {} desde {} hacia {}".format(
                        paquete_ip, destination_address, direccion_router_actual, direccion_next_hop))
                    
                    # Decrementar TTL antes de reenviar
                    parsed_packet['ttl'] = ttl - 1
                    
                    # Si el siguiente salto es el router default (puerto 7000),
                    # modificar el destino del paquete para que sea el default
                    if next_hop_port == 7000:
                        parsed_packet['dest_ip'] = next_hop_ip
                        parsed_packet['dest_port'] = next_hop_port
                    
                    # Reenviar el paquete
                    packet_to_send = create_packet(parsed_packet)
                    sock.sendto(packet_to_send.encode(), (next_hop_ip, next_hop_port))
                else:
                    # No hay ruta disponible
                    print("No hay rutas hacia {} para paquete {}".format(destination_address, paquete_ip))
        
        except KeyboardInterrupt:
            print("\n\nCerrando router...")
            break
        except Exception as e:
            print("Error al procesar paquete: {}".format(e))
    
    # Cerrar socket
    sock.close()
    print("Router cerrado.")


if __name__ == "__main__":
    main()

