#!/usr/bin/env python3

from socket import *

serverPort = 12000

serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
print("O servidor está pronto para receber")

while True:
    print("Aguardando uma mensagem do cliente...")
    message, clientAddress = serverSocket.recvfrom(2048)
    print("Mensagem recebida do cliente:", message.decode())
    modifiedMessage = message.decode().upper()
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)
    print("Mensagem enviada ao cliente:", modifiedMessage)

