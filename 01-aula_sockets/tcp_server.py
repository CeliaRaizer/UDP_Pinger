#!/usr/bin/python3

from socket import *

serverPort = 12000 # Define a porta que será utilizada pelo servidor.


serverSocket = socket(AF_INET, SOCK_STREAM) # Cria o socket do servidor.

# Associa o socket à porta 12000. '' significa que o servidor pode aceitar conexões através das interfaces de rede disponíveis.
serverSocket.bind(('', serverPort))


# Coloca o servidor em modo de espera por conexões.O número 1 representa o tamanho da fila de conexões pendentes.
serverSocket.listen(1)

print('O servidor está ativo e pronto para receber os dados')


# Mantém o servidor funcionando continuamente. Depois de atender um cliente, ele volta a esperar outro.
while True:

    print('\nAguardando conexão com o cliente... Porta:', serverPort)


    # Aceita uma conexão que chegou ao servidor.
    # connectionSocket -> socket utilizado para conversar especificamente com esse cliente.
    # addr -> endereço do cliente conectado.
    connectionSocket, addr = serverSocket.accept()

    # Mostra o endereço do cliente que se conectou.
    print('Conexão estabelecida com o cliente:', addr)


    # Recebe os dados enviados pelo cliente.
    # recv(1024) -> recebe no máximo 1024 bytes.
    # decode() -> transforma os bytes recebidos em texto (string).
    sentence = connectionSocket.recv(1024).decode()

    print('Mensagem recebida do cliente:', sentence)

    capitalizedSentence = sentence.upper()

    # encode() -> transforma a string em bytes,
    connectionSocket.send(capitalizedSentence.encode())


    # Fecha a conexão com o cliente.
    connectionSocket.close()
