from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient
from uuid import uuid4
import os

from rabbitmq_client import publicar_rabbitmq
from kafka_client import publicar_kafka

app = FastAPI()

MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb://localhost:27017"
)

mongo_client = MongoClient(MONGO_URL)

db = mongo_client["pedidos_db"]
colecao = db["pedidos"]


class PedidoCreate(BaseModel):
    cliente: str
    produto: str
    quantidade: int


@app.post("/pedidos", status_code=201)
def criar_pedido(pedido: PedidoCreate):

    novo_pedido = {
        "id": str(uuid4()),
        "cliente": pedido.cliente,
        "produto": pedido.produto,
        "quantidade": pedido.quantidade,
        "status": "PENDENTE"
    }

    colecao.insert_one(novo_pedido)

    publicar_rabbitmq(novo_pedido)
    publicar_kafka(novo_pedido)

    novo_pedido.pop("_id", None)

    return novo_pedido


@app.get("/pedidos")
def listar_pedidos():

    pedidos = []

    for pedido in colecao.find():
        pedido.pop("_id", None)
        pedidos.append(pedido)

    return pedidos