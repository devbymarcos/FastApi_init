# FastAPI Boilerplate

Este projeto é um boilerplate simples para iniciar rapidamente novas APIs com FastAPI. A ideia é reutilizar esta base sempre que você precisar criar outros projetos e disponibilizá-la para outros devs.

## Objetivos
- Fornecer uma estrutura inicial clara e organizada.
- Incluir rotas, modelos e controladores de exemplo.
- Habilitar automaticamente a documentação (Swagger UI e ReDoc).
- Facilitar a execução local com Uvicorn e recarregamento automático.

## Principais recursos
- `FastAPI` com `APIRouter` para modularizar rotas.
- `Pydantic` para modelos (validação e schema).
- Swagger UI (`/docs`) e ReDoc (`/redoc`) prontos.
- Execução por `uvicorn` via `main.py` com `reload`.

## Estrutura do projeto
```
fastapi_app/
├── controllers/
│   └── user_controller.py
├── models/
│   └── user_model.py
├── routes/
│   └── users.py
└── main.py
```

## Requisitos
- Python 3.11+ (funciona em versões mais recentes também)
- Pip

## Como começar (Windows)
1. Criar e ativar o ambiente virtual:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
2. Instalar dependências mínimas:
   ```powershell
   pip install fastapi uvicorn
   ```
3. Executar o servidor:
   - Pela IDE (botão Play): o `main.py` já inicia o Uvicorn automaticamente.
   - Ou pelo terminal:
     ```powershell
     python main.py
     ```
     Alternativa:
     ```powershell
     uvicorn main:app --reload
     ```

## Endpoints de exemplo
- `GET /` — retorna `{"Hello": "World"}`
- `GET /users/` — lista de usuários de exemplo
- `GET /users/{user_id}` — usuário pelo id

## Documentação
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Personalizações rápidas
- Metadados da aplicação (em `main.py`):
  ```python
  app = FastAPI(title="FastAPI App", description="API de exemplo", version="1.0.0")
  ```
- Organize novas rotas criando mais arquivos em `routes/` e registrando com `app.include_router(...)`.
- Crie controladores em `controllers/` e modelos em `models/`.

## Como usar como template
- Clone este repositório e renomeie a pasta do projeto.
- Atualize `title`, `description` e `version` em `main.py`.
- Substitua os arquivos de exemplo (`users`) pelos seus domínios.
- Compartilhe com outros devs via Git (forks/PRs) ou publique como template no seu provedor de código.

## Boas práticas sugeridas
- Separar camadas: `routes` (HTTP) → `controllers` (lógica) → `models` (schemas).
- Usar `APIRouter` com `prefix` e `tags` por módulo.
- Validar entradas com `Pydantic` e adicionar `response_model` nos endpoints.
- Configurar variáveis de ambiente para credenciais/configs (ex.: `python-dotenv`).
- Habilitar CORS se necessário (ex.: `from fastapi.middleware.cors import CORSMiddleware`).

## Contribuição
Sinta-se à vontade para abrir issues e Pull Requests para melhorias.

---
Este boilerplate foi criado para acelerar o início de novos serviços com FastAPI, mantendo uma estrutura minimalista e pronta para evoluir conforme sua necessidade.