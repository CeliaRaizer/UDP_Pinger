# UDP Pinger – Cliente e Servidor UDP em Python

## 📌 Sobre o projeto

Este projeto foi desenvolvido como atividade prática da disciplina de Redes de Computadores, com o objetivo de estudar os fundamentos da programação de sockets UDP utilizando Python.

A aplicação implementa um sistema de **UDP Pinger**, semelhante ao comando `ping` tradicional, permitindo que um cliente envie mensagens para um servidor e calcule o tempo de ida e volta (*Round-Trip Time – RTT*) das mensagens recebidas.

O experimento também simula a perda de pacotes, permitindo observar na prática uma das características do protocolo UDP: a ausência de garantia de entrega dos datagramas.

## 🎯 Objetivos

- Compreender o funcionamento da comunicação utilizando sockets UDP.
- Implementar o envio e recebimento de datagramas.
- Utilizar as funções `socket()`, `sendto()` e `recvfrom()`.
- Configurar um tempo limite (*timeout*) para aguardar respostas.
- Calcular o tempo de ida e volta (RTT) dos pacotes.
- Identificar e contabilizar pacotes perdidos.

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Socket:** biblioteca nativa do Python para comunicação em rede.
- **UDP (User Datagram Protocol):** protocolo de transporte utilizado na comunicação.

## ⚙️ Funcionamento

A aplicação é composta por dois programas:

**1. Servidor (`UDPPingerServer.py`)**

- Aguarda o recebimento de datagramas UDP na porta `12000`.
- Recebe as mensagens enviadas pelo cliente.
- Converte o conteúdo recebido para letras maiúsculas.
- Simula a perda de aproximadamente 30% dos pacotes.
- Envia uma resposta ao cliente quando o pacote não é descartado.

**2. Cliente (`UDPPingerClient.py`)**

- Envia 10 mensagens de ping para o servidor.
- Utiliza numeração sequencial de 1 a 10.
- Inclui o horário de envio em cada mensagem.
- Aguarda até 1 segundo por uma resposta.
- Exibe a mensagem recebida e o RTT correspondente.
- Exibe `Request timed out` quando não recebe resposta dentro do tempo limite.

## 💓 UDP Heartbeat (Exercício opcional)

Além do UDP Pinger, a atividade propõe a implementação de um sistema **UDP Heartbeat**, utilizado para monitorar se uma aplicação continua em execução e identificar possíveis perdas de pacotes.

### Funcionamento

- O cliente envia periodicamente mensagens Heartbeat para o servidor utilizando UDP.
- Cada mensagem contém um número de sequência e o horário de envio.
- O servidor recebe as mensagens e acompanha a sequência dos pacotes.
- Quando identifica intervalos ou sequências ausentes, pode detectar possíveis perdas de pacotes.
- Caso o servidor deixe de receber mensagens durante um determinado período, pode considerar que a aplicação cliente parou de funcionar.

### Objetivos

- Monitorar a disponibilidade de uma aplicação.
- Detectar perdas de pacotes UDP.
- Calcular intervalos entre mensagens recebidas.
- Compreender mecanismos de monitoramento utilizando comunicação sem conexão.

## 📂 Estrutura do projeto

```text
UDP-Pinger/
│
├── UDPPingerServer.py
├── UDPPingerClient.py
└── README.md
```

## ▶️ Como executar

### Pré-requisitos

- Python 3 instalado na máquina.
- Terminal ou editor de código, como o Visual Studio Code.

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/UDP-Pinger.git
```

### 2. Acessar a pasta do projeto

```bash
cd UDP-Pinger
```

### 3. Executar o servidor

Em um primeiro terminal, execute:

```bash
python UDPPingerServer.py
```

O servidor ficará aguardando as mensagens do cliente na porta `12000`.

### 4. Executar o cliente

Abra um segundo terminal e execute:

```bash
python UDPPingerClient.py
```

Por padrão, os testes podem ser realizados utilizando `localhost` (`127.0.0.1`), permitindo que cliente e servidor sejam executados na mesma máquina.

## 📊 Resultados esperados

Durante a execução, o cliente poderá apresentar dois tipos de resultado:

**Quando o servidor responde:**

```text
Ping 1: Resposta recebida: PING 1 ...
RTT: 0.001 segundos
```

**Quando ocorre perda de pacote:**

```text
Ping 2: Request timed out
```

Os resultados variam a cada execução devido à simulação aleatória de perda de pacotes realizada pelo servidor.

## 📚 Conceitos aplicados

| Conceito | Descrição |
|---|---|
| UDP | Protocolo de transporte sem conexão e sem garantia de entrega. |
| Socket | Interface utilizada para realizar a comunicação entre processos pela rede. |
| `AF_INET` | Indica a utilização do protocolo IPv4. |
| `SOCK_DGRAM` | Define um socket que utiliza datagramas UDP. |
| `sendto()` | Envia um datagrama para um endereço IP e uma porta específicos. |
| `recvfrom()` | Recebe um datagrama e identifica o endereço de origem. |
| Timeout | Define o tempo máximo de espera por uma resposta. |
| RTT | Tempo necessário para uma mensagem ir até o servidor e retornar ao cliente. |
| Perda de pacotes | Situação em que um pacote enviado não recebe a resposta esperada. |

## 🎓 Aprendizados

Com o desenvolvimento desta atividade, foi possível compreender na prática como funciona a comunicação entre cliente e servidor utilizando o protocolo UDP, além de observar suas características em relação à confiabilidade, perda de pacotes e tempo de resposta.

Também foi possível aplicar conceitos importantes de programação de redes, manipulação de sockets e medição de desempenho da comunicação.

---

**Disciplina:** Redes de Computadores  
**Linguagem:** Python  
**Atividade:** UDP Pinger
