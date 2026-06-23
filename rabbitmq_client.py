import json
import pika
import os


def publicar_rabbitmq(pedido):

    host = os.getenv("RABBITMQ_HOST", "localhost")

    try:

        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host=host)
        )

        channel = connection.channel()

        channel.queue_declare(
            queue="pedidos_criados"
        )

        channel.basic_publish(
            exchange="",
            routing_key="pedidos_criados",
            body=json.dumps({
                "id": pedido["id"],
                "cliente": pedido["cliente"]
            })
        )

        connection.close()

    except Exception as e:
        print(f"RabbitMQ erro: {e}")