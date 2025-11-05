## API Banco — Documentação técnica

Este repositório contém uma API REST implementada com FastAPI que expõe operações CRUD para gerenciamento de usuários.

Principais tecnologias
- FastAPI — framework HTTP assíncrono para construção de APIs em Python.
- SQLAlchemy — ORM utilizado para mapeamento de entidades e acesso ao banco de dados.
- PyMySQL — driver para conexão com servidores MySQL (aplicável quando a configuração usa MySQL).

Observação sobre o ambiente de execução
O projeto foi concebido para ser executado em ambientes de desenvolvimento ou produção com Python 3.10+. As instruções abaixo usam um ambiente virtual para isolar dependências.

## Estrutura e arquitetura

- `main.py` — ponto de entrada da aplicação; define modelos Pydantic, modelos ORM e rotas HTTP.
- `requirements.txt` — lista de dependências.
- `usuarios.db` (opcional) — arquivo SQLite gerado automaticamente se a aplicação for configurada para SQLite.

O design segue um padrão simples de camadas:
- Camada de entrada: rotas FastAPI que recebem e retornam objetos JSON;
- Validação/serialização: modelos Pydantic para entrada e saída de dados;
- Persistência: modelos SQLAlchemy (ORM) para persistir entidades em banco relacional.

## Pré-requisitos

- Python 3.10 ou superior
- Um gerenciador de pacotes (pip)
- Opcional: servidor MySQL acessível caso opte por usar MySQL em vez de SQLite

## Instalação

1. Criar e ativar um ambiente virtual (recomendado):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Instalar dependências:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Configuração do banco de dados

O código suporta dois modos de execução conforme a configuração em `main.py`:

- MySQL (padrão no código atual): configurar variáveis `USERNAME`, `PASSWORD`, `HOST`, `PORT` e `DATABASE` dentro de `main.py` para apontar ao servidor MySQL. O `DATABASE_URL` é construído usando o dialeto `mysql+pymysql`.
- SQLite (alternativa para testes locais): ajustar `DATABASE_URL` para `sqlite:///./usuarios.db` e garantir `connect_args={"check_same_thread": False}` ao criar o engine.

Ao iniciar a aplicação, as tabelas são criadas automaticamente via `Base.metadata.create_all(bind=engine)` se não existirem.

## Modelos de dados

- ORM (SQLAlchemy) — `UsuarioDB` com campos:
	- `id` (Integer, primary key, autoincrement)
	- `nome` (String)
	- `idade` (Integer)
	- `estado` (String)

- Pydantic — `Usuario` para validação de entrada com os campos `nome`, `idade`, `estado`.

## Endpoints

1. Health / root

	 - Método: GET
	 - Path: `/`
	 - Descrição: retorna um status simples indicando que a API está operacional.

2. Criar usuário

	 - Método: POST
	 - Path: `/usuario/`
	 - Request body (application/json):

```json
{
	"nome": "string",
	"idade": 0,
	"estado": "string"
}
```

	 - Response: objeto do usuário criado (inclui `id`).

3. Obter usuário

	 - Método: GET
	 - Path: `/usuario/{usuario_id}`
	 - Respostas:
		 - 200: objeto do usuário
		 - 404: usuário não encontrado

4. Atualizar usuário

	 - Método: PUT
	 - Path: `/usuario/{usuario_id}`
	 - Request body: mesmo formato do endpoint de criação
	 - Respostas:
		 - 200: usuário atualizado
		 - 404: usuário não encontrado

5. Deletar usuário

	 - Método: DELETE
	 - Path: `/usuario/{usuario_id}`
	 - Respostas:
		 - 204: operação bem-sucedida sem conteúdo
		 - 404: usuário não encontrado

## Exemplos de uso

Criar usuário via curl:

```bash
curl -X POST "http://127.0.0.1:8000/usuario/" \
	-H "Content-Type: application/json" \
	-d '{"nome":"Ana Silva","idade":30,"estado":"SP"}'
```

Obter usuário:

```bash
curl http://127.0.0.1:8000/usuario/1
```

## Tratamento de erros

- Validação de entrada é realizada por Pydantic; requisições com payloads inválidos recebem 422 com detalhes de erro.
- Operações de leitura/atualização/deleção retornam 404 quando a entidade solicitada não é encontrada.

## Considerações de segurança e produção

- Não armazene credenciais em texto claro no código fonte. Utilize variáveis de ambiente ou um gerenciador de segredos.
- Para produção, execute a API atrás de um servidor de aplicações (ex.: gunicorn + uvicorn workers) e ative TLS.
- Habilite políticas de CORS apenas para domínios necessários.
- Limite de taxa e autenticação não estão implementados; se necessário, adicione OAuth2/JWT e rate limiting.

## Testes e validação

- Recomenda-se criar testes automatizados (unitários e de integração) para cobrir os fluxos CRUD e cenários de erro.
- Para testes de integração com banco, use bancos em memória (SQLite) ou fixtures de banco isoladas.

## Execução

Iniciar servidor de desenvolvimento:

```bash
uvicorn main:app --reload
```

## Contribuição

- Abra uma issue descrevendo o problema ou a feature desejada.
- Para mudanças de código, crie um branch com commits pequenos e submit um pull request com descrição clara e testes quando aplicável.

## Licença

Especifique aqui a licença do projeto (por exemplo: MIT, Apache-2.0) conforme aplicável.
