import random 
from socket import *
import time

serverSocket = socket(AF_INET, SOCK_DGRAM) 

serverSocket.bind(('', 12000))

serverSocket.settimeout(10)

# ----- Estado do monitoramento de Heartbeat -----
expected_seq = 1
last_receive_time = None

while True:
    try:
        message, address = serverSocket.recvfrom(1024)
        parts = message.decode().split()

        if parts[0] == 'Ping':

            rand = random.randint(0, 10)

            if rand >= 4:
                serverSocket.sendto(message.upper(), address)

        elif parts[0] == 'Heartbeat':

            seq = int(parts[1])
            receive_time = time.time()

            if seq > expected_seq:
                print(f'Pacote perdido: {seq - expected_seq}')


            if last_receive_time is not None:  #Recebimento anterior existe
                intervalo = receive_time - last_receive_time
                print(f'Heartbeat {seq} | intervalo: {intervalo:.3f}s')
            else:
                print(f'Heartbeat {seq} recebido')

            last_receive_time = receive_time
            expected_seq = seq + 1

    except timeout:
        print('Cliente pode ter parado de enviar Heartbeats.')
        expected_seq = 1
        last_receive_time = None