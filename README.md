# WorkFlow-App

Aplicação para organizar e acompanhar fluxos de trabalho. Atualmente, este repositório contém uma API inicial FastAPI com verificações simples de disponibilidade; ainda não implementa funcionalidades de produto.

**Estado:** em desenvolvimento.

## Estado atual

- `GET /` retorna uma mensagem e o status da API.
- `GET /health` retorna o status de saúde da API.
- A documentação interativa do FastAPI fica disponível em `/docs`.
- Os testes automatizados cobrem as duas rotas.

Ainda não existem funcionalidades financeiras, dashboard, autenticação, acesso a banco de dados, modelos ou schemas de domínio, nem integração com IA. `src/database.py`, `src/models.py` e `src/schemas.py` estão vazios. SQLite aparece apenas como possibilidade no README inicial remoto e não está implementado nem configurado.

## Estrutura

```text
assets/
  images/       Capturas de ecrã e recursos visuais (vazio atualmente)
docs/           Documentação adicional (vazio atualmente)
src/
  main.py       Aplicação FastAPI e rotas
  database.py   Reservado para uso futuro; vazio atualmente
  models.py     Reservado para uso futuro; vazio atualmente
  schemas.py    Reservado para uso futuro; vazio atualmente
tests/
  test_main.py  Testes das rotas existentes
.env.example    Modelo vazio; nenhuma variável de ambiente está definida
requirements.txt
```

## Pré-requisitos

- Windows e PowerShell.
- Python 3.14 para usar o ambiente virtual existente deste workspace. A versão do Python no `PATH` pode ser diferente; use o interpretador do `.venv` nos comandos abaixo.

## Ambiente virtual e dependências

No PowerShell, a partir da pasta do projeto:

```powershell
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Se o ambiente virtual ainda não existir, crie-o uma única vez com Python 3.14 antes da ativação:

```powershell
py -3.14 -m venv .venv
```

Se a política do PowerShell impedir a ativação, não é necessário alterar a política: invoque o interpretador do ambiente diretamente:

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

O manifesto lista FastAPI, Uvicorn, SQLAlchemy, Pydantic, python-dotenv, pytest e httpx. As dependências não estão fixadas em versões; portanto, o arquivo não reproduz exatamente o conjunto instalado. SQLAlchemy e python-dotenv não são usados diretamente pelo código atual; Pydantic também não é importado diretamente pela aplicação ou pelos testes atuais.

## Executar a API

Com o `.venv` ativado, inicie o servidor:

```powershell
python -m uvicorn src.main:app --reload
```

Ou, sem ativar o ambiente:

```powershell
.\.venv\Scripts\python.exe -m uvicorn src.main:app --reload
```

Endereços locais padrão:

- API: <http://127.0.0.1:8000/>
- Saúde: <http://127.0.0.1:8000/health>
- Documentação interativa: <http://127.0.0.1:8000/docs>

## Testes

Com o `.venv` ativado:

```powershell
python -m pytest -v
```

Ou use diretamente o interpretador do ambiente:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Capturas de ecrã

Quando existirem, as imagens do projeto ficam em `assets/images/`.

## Variáveis de ambiente

`.env.example` está vazio e a aplicação atual não lê variáveis de ambiente. Não há variáveis de configuração definidas ou necessárias neste estágio. Arquivos `.env` locais e suas variantes são ignorados pelo Git; não adicione credenciais ao código ou ao repositório.

## Autora

**Mariana** · [@marianavagostini-byte](https://github.com/marianavagostini-byte)
