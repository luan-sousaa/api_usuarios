# API Banco — instruções

Este pequeno projeto FastAPI usa SQLite (arquivo `usuarios.db`) e SQLAlchemy.

Instalação (recomendo um virtualenv):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Rodando a API (desenvolvimento):

```bash
uvicorn main:app --reload
```

Testando endpoints com curl:

```bash
curl -X POST "http://127.0.0.1:8000/usuario/" -H "Content-Type: application/json" -d '{"nome":"Ana","idade":30,"estado":"SP"}'
```

Observações:
- O arquivo SQLite será criado automaticamente como `usuarios.db` na raiz do projeto.
- Endpoints implementados: criar, obter, atualizar, deletar.
