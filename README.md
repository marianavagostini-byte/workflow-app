# WorkFlow App

**Early-stage workflow API built with Python, FastAPI, and pytest.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)

**Status:** In development — product features are planned, not implemented yet.

## What Exists Today

- **Implemented:** `GET /` returns API status
- **Implemented:** `GET /health` returns health status
- **Implemented:** interactive FastAPI docs at `/docs`
- **Implemented:** pytest tests covering both routes
- **Planned:** workflow domain models, persistence, authentication, and product endpoints

## Architecture

![Architecture](docs/images/architecture.svg)

```mermaid
flowchart LR
    Client --> FastAPI[FastAPI app]
    FastAPI --> Root[GET /]
    FastAPI --> Health[GET /health]
    Root --> JSON[JSON response]
    Health --> JSON
    Pytest[pytest + TestClient] --> FastAPI
```

## How It Works

1. A client sends an HTTP request.
2. FastAPI routes it to the status or health handler.
3. The handler returns a small JSON response.
4. Automated tests verify both responses.

## Usage Example

```bash
curl http://127.0.0.1:8000/health
# {"status":"healthy"}
```

## Getting Started

```bash
git clone https://github.com/marianavagostini-byte/workflow-app.git
cd workflow-app
python -m venv .venv
python -m pip install -r requirements.txt
python -m uvicorn src.main:app --reload
```

## Interactive API Docs (Swagger)

![Swagger UI](docs/images/swagger.png)

Run the app locally (see Getting Started above), then open http://127.0.0.1:8000/docs in your browser to explore the interactive Swagger documentation.

The implemented routes are only:

- `GET /`
- `GET /health`

## Testing

```bash
python -m pytest -v
```

## Project Structure

```text
src/main.py        FastAPI application and routes
src/database.py    Reserved for future persistence (currently empty)
src/models.py      Reserved for future domain models (currently empty)
src/schemas.py     Reserved for future schemas (currently empty)
tests/test_main.py Tests for the implemented routes
```

## Author

**Mariana Vieira** · [GitHub](https://github.com/marianavagostini-byte) · [LinkedIn](https://www.linkedin.com/in/mariana-vieira-1b4980213/)
