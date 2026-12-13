import time
from socket import *

serverName = '127.0.0.1'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_DGRAM)

# ---------- PING ----------
clientSocket.settimeout(1)

rtts = []
total = 10

for i in range(1, total + 1):

    send_time = time.time()
    message = f'Ping {i} {send_time}'.encode()

    clientSocket.sendto(message, (serverName, serverPort))

    try:
        message, serverAddress = clientSocket.recvfrom(1024)

        rtt = time.time() - send_time
        rtts.append(rtt)

        print(f'Ping {i}: {message.decode()}')
        print(f'RTT: {rtt:.6f} segundos')

    except timeout:
        print('Request timed out')


# ---------- ESTATÍSTICAS ----------
#recebidos
received = len(rtts)
#perdidos
lost = total - received

print('\n--- Estatísticas ---')
print(f'Enviados: {total}')
print(f'Recebidos: {received}')
print(f'Perdidos: {lost}')
print(f'Perda: {lost / total * 100:.1f}%')

if rtts:
    print(f'Menor RTT: {min(rtts):.6f} segundos')
    print(f'Maior RTT: {max(rtts):.6f} segundos')
    print(f'RTT médio: {sum(rtts) / len(rtts):.6f} segundos \n')


# ---------- HEARTBEAT ----------
clientSocket.settimeout(None)

for i in range(1, 16):

    if i == 5:
        print('Heartbeat 5 perdido')
        time.sleep(1)

        continue

    send_time = time.time()
    message = f'Heartbeat {i} {send_time}'.encode()

    clientSocket.sendto(message, (serverName, serverPort))

    print(f'Heartbeat {i} enviado')

    time.sleep(1)

clientSocket.close()