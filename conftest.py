import pytest
from fastapi.testclient import TestClient

from main import app, colecao


@pytest.fixture
def client():

    colecao.delete_many({})

    with TestClient(app) as c:
        yield c

    colecao.delete_many({})