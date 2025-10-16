# Experimento 7.4 - PUB-SUB com ZeroMQ e Serialização

## Descrição

Este projeto demonstra o uso do padrão **PUB-SUB** (Publisher-Subscriber) do ZeroMQ com mensagens multipart, permitindo a publicação de dados em diferentes canais (tópicos) e utilizando dois formatos de serialização: **JSON** e **Protocol Buffers**.

O servidor publica ciclicamente informações de 3 pessoas em dois canais distintos (`json` e `protob`), enquanto clientes específicos se inscrevem em um dos canais para receber e processar os dados no formato correspondente.

## Funcionalidades

- **Mensagens Multipart**: Utiliza o primeiro frame como tópico e o segundo como payload
- **Serialização JSON**: Formato legível e amplamente compatível
- **Serialização Protocol Buffers**: Formato binário eficiente e compacto
- **Publicação Cíclica**: O servidor envia dados das 3 pessoas sequencialmente a cada 1 segundo
- **Seletividade de Tópicos**: Clientes escolhem o canal de interesse

## Como Rodar com Poetry

### 1. Instalar dependências

```bash
poetry install
```

### 2. Gerar código do Protocol Buffers (se necessário)

```bash
protoc --python_out=. person.proto
```

### 3. Executar o servidor

Em um terminal:

```bash
poetry run python server.py
```

### 4. Executar o cliente JSON

Em outro terminal:

```bash
poetry run python client_json.py
```

### 5. Executar o cliente Protocol Buffers

Em outro terminal:

```bash
poetry run python client_proto.py
```

## Estrutura do Projeto

```
exp7_3/
├── person.proto          # Definição do schema Protocol Buffers
├── person_pb2.py         # Código gerado pelo protoc
├── server.py             # Servidor PUB que publica nos canais
├── client_json.py        # Cliente SUB inscrito no canal JSON
├── client_proto.py       # Cliente SUB inscrito no canal Protobuf
├── pyproject.toml        # Configuração do Poetry
└── README.md             # Este arquivo
```

## Pessoas Cadastradas

1. **Rickelme G Dias** - Matrícula: 224276
2. **Rafael Rocha Leite** - Matrícula: 222469
3. **Jhonatan Frossard** - Matrícula: 200304

## Casos de Uso

### 1. **Sistema de Telemetria e Monitoramento**
Sensores IoT publicam dados em diferentes canais (temperatura, pressão, umidade). Aplicações específicas se inscrevem apenas nos canais relevantes, processando dados em JSON para dashboards web e em Protobuf para análise de alto desempenho.

### 2. **Feed de Notícias e Alertas Multi-Plataforma**
Um servidor de notícias publica em tópicos categorizados (esportes, política, tecnologia). Aplicações mobile recebem dados em JSON para facilitar parsing, enquanto sistemas de análise em tempo real utilizam Protobuf para reduzir latência e largura de banda.

### 3. **Streaming de Dados Financeiros**
Uma bolsa de valores transmite cotações em múltiplos canais (ações, criptomoedas, commodities). Traders recebem dados em Protobuf para execução rápida de algoritmos, enquanto interfaces web consomem JSON para exibição visual aos usuários.
