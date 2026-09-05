import random 
from socket import *

# Criar um socket UDP
serverSocket = socket(AF_INET, SOCK_DGRAM)  # inet - ipv4 , sock_dgram - udp

# Atribuir endereço IP e número da porta ao socket
#O '' significa que o servidor aceita pacotes destinados a qualquer endereço IP da própria máquina.
serverSocket.bind(('', 12000))

while True:
    # Gerar um número aleatório entre 0 e 10
    rand = random.randint(0, 10)

    # Receber o pacote do cliente junto com o endereço de origem, recvfrom-receber um datagrama UDP , recebe mensagem e endereço do cliente
    message, address = serverSocket.recvfrom(1024)

    #colocar a mensagem recebida em maiúsculas
    message = message.upper()

    # se o número aleatório for menor que 4, considerar o pacote perdido e não enviar uma resposta
    if rand < 4:
        continue

    # caso contrário, o servidor responde, sendto envia a mensagem para o endereço do cliente
    serverSocket.sendto(message, address) 