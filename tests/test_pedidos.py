def test_criar_pedido(client):

    response = client.post(
        "/pedidos",
        json={
            "cliente": "Camila",
            "produto": "Figure Frieren",
            "quantidade": 1
        }
    )

    assert response.status_code == 201

    dados = response.json()

    assert dados["cliente"] == "Camila"
    assert dados["produto"] == "Figure Frieren"
    assert dados["status"] == "PENDENTE"


def test_listar_pedidos(client):

    client.post(
        "/pedidos",
        json={
            "cliente": "Camila",
            "produto": "Figure Fern",
            "quantidade": 2
        }
    )

    response = client.get("/pedidos")

    assert response.status_code == 200

    dados = response.json()

    assert len(dados) == 1


def test_listagem_vazia(client):

    response = client.get("/pedidos")

    assert response.status_code == 200
    assert response.json() == []