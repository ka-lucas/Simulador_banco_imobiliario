# Desafio BP — Simulador de Banco Imobiliário

HTTP API que simula uma partida de um "Banco Imobiliário" simplificado entre
quatro bots (`impulsivo`, `exigente`, `cauteloso`, `aleatorio`) e devolve o
vencedor e o ranking por saldo.

## Rodando local

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8080
curl http://localhost:8080/jogo/simular
```

## Rodando com Docker

```bash
docker compose up --build
# ou, sem compose:
# docker build -t desafio-bp . && docker run -p 8080:8080 desafio-bp
curl http://localhost:8080/jogo/simular
```

```json
{ "vencedor": "cauteloso",
  "jogadores": ["cauteloso", "aleatorio", "exigente", "impulsivo"] }
```

Documentação interativa em `http://localhost:8080/docs`.

➡️ **Guia completo de execução, testes, Docker e decisões de projeto:
[COMMENTS.md](COMMENTS.md).**

```bash
pytest -q   # testes (instale antes: pip install -r requirements-dev.txt)
```
