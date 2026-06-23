# API de Pedidos

## Descrição

API desenvolvida com FastAPI para gerenciamento de pedidos.

A aplicação utiliza:

* MongoDB para persistência de dados
* RabbitMQ para publicação de mensagens
* Kafka para publicação de eventos
* Docker Compose para orquestração dos serviços

## Estrutura do Pedido

Cada pedido possui:

* id
* cliente
* produto
* quantidade
* status

O status inicial de todo pedido é PENDENTE.

## Executar o Projeto

Subir todos os serviços:

```bash
docker compose up -d
```

Verificar containers:

```bash
docker ps
```

## Executar a API

A API ficará disponível em:

http://localhost:8000

Documentação Swagger:

http://localhost:8000/docs

## Executar os Testes

```bash
python -m pytest -v
```

## Tecnologias Utilizadas

* FastAPI
* MongoDB
* RabbitMQ
* Kafka
* Zookeeper
* Docker
* Pytest
