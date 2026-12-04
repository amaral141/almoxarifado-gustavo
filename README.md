# Almoxarifado

**Nome:** Gustavo Amaral  
**Turma:** Vespertino

## Sobre o projeto

API em Python e FastAPI que controla o estoque, os usuários e as solicitações de compra de um almoxarifado.

## Organização das pastas

- `api`: identificação de quem está logado e erros da API.
- `produtos`: produtos e controle do estoque.
- `usuarios`: usuários, papéis, permissões e login.
- `solicitacoes`: solicitações de compra e fluxo de aprovação.
- `testes`: testes do sistema.

## Como subir a API

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Depois abra http://localhost:8000/docs.

## Como rodar o teste

```bash
python -m testes.teste_api
```