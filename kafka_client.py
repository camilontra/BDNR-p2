import json
import os

from kafka import KafkaProducer


def publicar_kafka(pedido):

    host = os.getenv(
        "KAFKA_BOOTSTRAP",
        "localhost:9092"
    )

    try:

        producer = KafkaProducer(
            bootstrap_servers=host,
            value_serializer=lambda v: json.dumps(v).encode("utf-8")
        )

        producer.send(
            "pedidos",
            {
                "evento": "pedido_criado",
                "id": pedido["id"]
            }
        )

        producer.flush()

    except Exception as e:
        print(f"Kafka erro: {e}")