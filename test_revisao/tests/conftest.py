from fastapi.testclient import TestClient
import pytest

try:
    from app.main import app  # ajuste este import para o seu projeto
except Exception:
    app = None


@pytest.fixture
def client():
    if app is None:
        raise RuntimeError(
            "Não foi possível importar a FastAPI `app`. Ajuste `from app.main import app` em tests/conftest.py"
        )
    return TestClient(app)


@pytest.fixture
def token(client):
    # Faz login usando as credenciais do usuário de exemplo e retorna o access_token
    resp = client.post("/auth/login", data={"username": "aluno", "password": "senha123"})
    if resp.status_code != 200:
        raise RuntimeError("Falha ao obter token de teste: status %s" % resp.status_code)
    return resp.json().get("access_token")
