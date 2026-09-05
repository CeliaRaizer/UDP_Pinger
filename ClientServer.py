import time
from socket import *

# Criar socket UDP, AF_INET - IPv4, SOCK_DGRAM - UDP
client_socket = socket(AF_INET, SOCK_DGRAM)

# Atribuir um tempo limite de 1 segundo para o socket
client_socket.settimeout(1)

# Definir o servidor
serverName = '127.0.0.1'
serverPort = 12000  # porta definida no servidor

rtts = []  # Lista para armazenar os tempos de ida e volta (RTTs)

lost_packets = 0

for i in range(1, 11):

    # Guarda o horário atual de envio
    send_time = time.time()

    # Cria a mensagem e codifica em bytes
    message = f'Ping {i} {send_time}'.encode()

    # Envia a mensagem para o servidor
    client_socket.sendto(message, (serverName, serverPort))

    try:
        # Aguarda a resposta do servidor
        message, serverAddress = client_socket.recvfrom(1024)

        # Guarda o horário em que a resposta chegou
        receive_time = time.time()

        # Exibe a resposta do servidor
        print(message.decode())

        # Calcula o RTT tempo de ida e volta (Round Trip Time)
        rtt = receive_time - send_time

        # Armazena o RTT na lista
        rtts.append(rtt)

        # Exibe o RTT
        print(f"RTT: {rtt:.6f} segundos")

    except timeout:
        # Se passar de 1 segundo sem resposta
        print("Request timed out")
        lost_packets += 1

# Calcula as estatísticas
if rtts:
    min_rtt = min(rtts)
    max_rtt = max(rtts)
    avg_rtt = sum(rtts) / len(rtts)

    packet_loss = (lost_packets / 10) * 100

# Exibe os resultados finais 
print("\n--- Estatísticas ---")
print(f"RTT mínimo: {min_rtt:.6f} segundos") 
print(f"RTT máximo: {max_rtt:.6f} segundos") 
print(f"RTT médio: {avg_rtt:.6f} segundos") 
print(f"Perda de pacotes: {packet_loss:.2f}%")