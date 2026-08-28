#!/usr/bin/python3

from socket import *

from datetime import datetime #datatime- obtem a data e hora atual

serverPort = 12000 

serverSocket = socket(AF_INET, SOCK_STREAM) #cria o socket TCP, AF_INET- IPV4
serverSocket.bind(('', serverPort)) #associa o socket a porta 12000
serverSocket.listen(1) #coloca o servidor em modo de espera por conexões

print("Servidor TCP Ativo e aguardando conexões...")

while True:
    connectionSocket, addr = serverSocket.accept() #aceita a conexão do cliente
    print("Conexão estabelecida com:", addr)

    request = connectionSocket.recv(1024).decode().lower() #recebe a solicitação do cliente
    agora = datetime.now() #obtem a data e hora atual

    if request == 'data':
        response = agora.strftime("%d/%m/%Y") #formata a data
    elif request == 'hora':
        response = agora.strftime("%H:%M:%S") #formata a hora
    elif request == 'datahora':
        response = agora.strftime('%d/%m/%Y %H:%M:%S') #formata a data e hora
    else:
        response = "Solicitação inválida"

    connectionSocket.send(response.encode()) #envia a resposta para o cliente
    connectionSocket.close() 


    print('Conexão encerrada.')