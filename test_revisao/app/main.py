from fastapi import FastAPI, HTTPException, Depends, Request, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timedelta
from jose import jwt, JWTError

app = FastAPI()

# --- Models


class TaskIn(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    status: Optional[str] = None


class Task(TaskIn):
    id: int


# --- In-memory storage (para fins de exercício)
_tasks: dict[int, dict] = {}
_next_id = 1
_allowed_status = {"pendente", "em_andamento", "concluida"}

# --- Auth setup
SECRET_KEY = "changeme-secret-for-tests"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# usuário de exemplo (senha em texto claro apenas para o exercício)
fake_user_db = {"aluno": {"username": "aluno", "password": "senha123"}}


def verify_password(plain_password, stored_password):
    return plain_password == stored_password


def authenticate_user(username: str, password: str):
    user = fake_user_db.get(username)
    if not user:
        return False
    if not verify_password(password, user["password"]):
        return False
    return user


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = fake_user_db.get(username)
    if user is None:
        raise credentials_exception
    return user


# --- Endpoints


@app.post("/auth/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    access_token = create_access_token({"sub": user["username"]})
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/tarefas", status_code=status.HTTP_201_CREATED)
def criar_tarefa(payload: TaskIn):
    global _next_id
    if not payload.titulo:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)
    tarefa = payload.model_dump() if hasattr(payload, "model_dump") else payload.dict()
    tarefa_id = _next_id
    tarefa["id"] = tarefa_id
    if tarefa.get("status") is None:
        tarefa["status"] = "pendente"
    _tasks[tarefa_id] = tarefa
    _next_id += 1
    return tarefa


@app.get("/tarefas")
def listar_tarefas():
    return list(_tasks.values())


@app.delete("/tarefas/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_tarefa(tarefa_id: int, _user: dict = Depends(get_current_user)):
    if tarefa_id not in _tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    del _tasks[tarefa_id]
    return None


@app.put("/tarefas/{tarefa_id}")
def atualizar_tarefa(tarefa_id: int, payload: TaskIn, _user: dict = Depends(get_current_user)):
    if tarefa_id not in _tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    if payload.status is not None and payload.status not in _allowed_status:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="status inválido")
    tarefa = _tasks[tarefa_id]
    if payload.titulo is not None:
        tarefa["titulo"] = payload.titulo
    if payload.descricao is not None:
        tarefa["descricao"] = payload.descricao
    if payload.status is not None:
        tarefa["status"] = payload.status
    _tasks[tarefa_id] = tarefa
    return tarefa

