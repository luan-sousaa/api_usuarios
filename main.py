from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

app = FastAPI()

USERNAME = "root"        
PASSWORD = ""   
HOST = "localhost"       
PORT = "3306"
DATABASE = "api_usuarios"

DATABASE_URL = f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

# Cria conexão
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# modelo do banco de dados
class UsuarioDB(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    idade = Column(Integer)
    estado = Column(String(50))

Base.metadata.create_all(bind=engine)

# modelo Pydantic (para validação)
class Usuario(BaseModel):
    nome: str
    idade: int
    estado: str

# rotas da API
@app.get("/")
def read_root():
    return {"message": "API conectada ao MySQL com sucesso!"}

# Criar novo usuário
@app.post("/usuario/")
def criar_usuario(usuario: Usuario):
    db = SessionLocal()
    novo_usuario = UsuarioDB(nome=usuario.nome, idade=usuario.idade, estado=usuario.estado)
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    db.close()
    return {"message": "Usuário criado com sucesso", "usuario": novo_usuario.__dict__}

# Obter usuário
@app.get("/usuario/{usuario_id}")
def obter_usuario(usuario_id: int):
    db = SessionLocal()
    usuario = db.query(UsuarioDB).filter(UsuarioDB.id == usuario_id).first()
    db.close()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return usuario.__dict__

# Atualizar usuário
@app.put("/usuario/{usuario_id}")
def atualizar_usuario(usuario_id: int, usuario: Usuario):
    db = SessionLocal()
    usuario_db = db.query(UsuarioDB).filter(UsuarioDB.id == usuario_id).first()
    if not usuario_db:
        db.close()
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    usuario_db.nome = usuario.nome
    usuario_db.idade = usuario.idade
    usuario_db.estado = usuario.estado
    db.commit()
    db.refresh(usuario_db)
    db.close()
    return {"message": "Usuário atualizado com sucesso", "usuario": usuario_db.__dict__}

# Deletar usuário
@app.delete("/usuario/{usuario_id}")
def deletar_usuario(usuario_id: int):
    db = SessionLocal()
    usuario = db.query(UsuarioDB).filter(UsuarioDB.id == usuario_id).first()
    if not usuario:
        db.close()
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    db.delete(usuario)
    db.commit()
    db.close()
    return {"message": f"Usuário {usuario_id} deletado com sucesso"}
