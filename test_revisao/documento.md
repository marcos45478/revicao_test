# Relatório da API de Tarefas com Autenticação JWT

## 1. Objetivo
Este projeto implementa uma API em FastAPI para gerenciar tarefas, com suporte a criação, listagem, atualização e exclusão. Também inclui autenticação JWT para proteger operações sensíveis.

## 2. Arquivos principais
- `app/main.py`: implementação da API e rotas.
- `tests/conftest.py`: fixtures para `TestClient` e token JWT.
- `tests/test_tarefas.py`: testes de criação, exclusão, listagem e atualização.
- `tests/test_auth.py`: teste de login.

## 3. Funcionamento da API

### 3.1 Autenticação
- Endpoint: `POST /auth/login`
- Forma esperada: `application/x-www-form-urlencoded`
- Dados aceitos: `username` e `password`
- Usuário de exemplo: `aluno` / `senha123`
- Retorno: `access_token` JWT no campo `access_token`

### 3.2 Rotas de tarefas
- `POST /tarefas`
  - Cria uma nova tarefa.
  - Retorna `201 Created`.
  - Se `status` não for informado, o campo é definido como `pendente`.
- `GET /tarefas`
  - Retorna lista de tarefas.
  - Retorna `200 OK`.
- `PUT /tarefas/{tarefa_id}`
  - Atualiza tarefa existente.
  - Exige token Bearer JWT no header `Authorization`.
  - Retorna `404 Not Found` se o ID não existir.
  - Retorna `422 Unprocessable Entity` quando o status não for válido.
- `DELETE /tarefas/{tarefa_id}`
  - Remove tarefa existente.
  - Exige token Bearer JWT.
  - Retorna `204 No Content` se removido.
  - Retorna `404 Not Found` se o ID não existir.

## 4. Mensagens de erro importantes
- `401 Unauthorized`: token ausente ou inválido em rotas protegidas.
- `404 Not Found`: tarefa não existe.
- `422 Unprocessable Entity`: validação falhou (campo obrigatório ausente ou status inválido).

## 5. Testes implementados
- `test_login_sucesso`: valida login correto e retorno de `200`.
- `test_criar_tarefa_sucesso`: valida criação de tarefa com `201`.
- `test_deletar_tarefa_com_token`: cria tarefa e deleta com JWT válido.
- `test_listar_tarefas_com_dados`: garante que há tarefas após criação.
- `test_update_tarefa_sucesso`: atualiza tarefa com JWT válido.
- `test_update_sem_token`: garante que `PUT` sem token retorna `401`.
- `test_update_tarefa_nao_existe`: garante `404` para ID inexistente.
- `test_update_status_invalido`: garante `422` para status inválido.
- `test_update_id_formato_incorreto`: valida erro de rota ao usar ID não numérico.

## 6. Observações
- O banco é em memória, portanto os dados não persistem entre execuções.
- A senha do usuário está em texto claro apenas para fins de demonstração.
- O JWT é assinado com uma chave fixa de desenvolvimento (`SECRET_KEY`).

## 7. Como rodar os testes
```powershell
.venv\Scripts\python -m pytest -q
```

## 8. Conclusão
Esta aplicação é adequada como atividade de revisão para os temas:
- status codes HTTP
- autorização JWT
- validação de rotas em FastAPI
- testes com Pytest

