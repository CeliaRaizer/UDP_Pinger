#!/usr/bin/python3

from socket import *

serverName = 'localhost'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM) #Cria o socket TCP , ipv4+tcp

print('O cliente TCP está ativo.\nIniciando conexão com o servidor:',
      serverName, serverPort, ':')

clientSocket.connect((serverName, serverPort)) #Conecta ao servidor
print('Conexão estabelecida com o servidor')

sentence = input('Informe a frase em minusculo: ')
clientSocket.send(sentence.encode())

modifiedSentence = clientSocket.recv(1024)
print('Resposta do servidor:', modifiedSentence.decode())

clientSocket.close()