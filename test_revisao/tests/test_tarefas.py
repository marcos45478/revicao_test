import pytest


def test_criar_tarefa_sucesso(client):
    payload = {"titulo": "Estudar Banco de Dados"}
    resp = client.post("/tarefas", json=payload)
    assert resp.status_code == 201


def test_deletar_tarefa_com_token(client, token):
    # criar uma tarefa para garantir que exista
    create = client.post("/tarefas", json={"titulo": "Para deletar"})
    tarefa = create.json()
    tid = tarefa.get("id", 1)
    headers = {"Authorization": f"Bearer {token}"}
    resp = client.delete(f"/tarefas/{tid}", headers=headers)
    assert resp.status_code == 204


def test_listar_tarefas_com_dados(client):
    # Garantir independência: criar uma tarefa antes de listar
    client.post("/tarefas", json={"titulo": "Tarefa para lista"})
    resp = client.get("/tarefas")
    assert resp.status_code == 200
    assert len(resp.json()) > 0


def test_update_tarefa_sucesso(client, token):
    # cria, atualiza e verifica
    create = client.post("/tarefas", json={"titulo": "Original"})
    tarefa = create.json()
    tarefa_id = tarefa.get("id", 1)
    headers = {"Authorization": f"Bearer {token}"}
    resp = client.put(f"/tarefas/{tarefa_id}", json={"titulo": "Atualizado"}, headers=headers)
    assert resp.status_code in (200, 204)


def test_update_sem_token(client):
    resp = client.put("/tarefas/1", json={"titulo": "X"})
    assert resp.status_code == 401


def test_update_tarefa_nao_existe(client, token):
    headers = {"Authorization": f"Bearer {token}"}
    resp = client.put("/tarefas/99999", json={"titulo": "X"}, headers=headers)
    assert resp.status_code == 404


def test_update_status_invalido(client, token):
    headers = {"Authorization": f"Bearer {token}"}
    create = client.post("/tarefas", json={"titulo": "S"})
    tarefa = create.json()
    tid = tarefa.get("id", 1)
    resp = client.put(f"/tarefas/{tid}", json={"status": "cancelada"}, headers=headers)
    assert resp.status_code == 422


def test_update_id_formato_incorreto(client, token):
    headers = {"Authorization": f"Bearer {token}"}
    resp = client.put("/tarefas/abc", json={"titulo": "X"}, headers=headers)
    assert resp.status_code in (422, 400)
