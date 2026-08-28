#!/usr/bin/env python3

from socket import *

serverName = 'localhost'
serverPort = 12000  

clientSocket = socket(AF_INET, SOCK_DGRAM)
print("O cliente UDP está ativo e pronto para enviar mensagens")

message = input("Informe uma frase em minúsculas: ")
clientSocket.sendto(message.encode(), (serverName, serverPort))

modifiedMessage, serverAddress = clientSocket.recvfrom(2048)

print("Mensagem recebida do servidor:", modifiedMessage.decode())
print("Endereço do servidor:", serverAddress)
print("Finalizando o cliente UDP...")

clientSocket.close()