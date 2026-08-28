#!/usr/bin/python3

from socket import *

serverName = 'localhost' 
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM) #cria o socket TCP, AF_INET- IPV4
clientSocket.connect((serverName, serverPort)) #conecta ao servidor

request = input("Digite 'data', 'hora' ou 'datahora': ") 

clientSocket.send(request.encode()) #envia a solicitação para o servidor
response = clientSocket.recv(1024).decode() #recebe a resposta do servidor
print("Resposta do servidor:", response)

clientSocket.close() 