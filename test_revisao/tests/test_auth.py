def test_login_sucesso(client):
    # Se o endpoint usa OAuth2PasswordRequestForm, envio deve ser form-encoded
    data = {"username": "aluno", "password": "senha123"}
    resp = client.post("/auth/login", data=data)
    assert resp.status_code == 200
