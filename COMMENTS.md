# COMMENTS.md — Guia de execução

Simulador de uma partida de um "Banco Imobiliário" simplificado, exposto como
uma HTTP API. Uma chamada ao endpoint roda **uma partida completa** entre quatro
bots e devolve o vencedor e o ranking por saldo.

```
GET /jogo/simular  →  200 application/json
{ "vencedor": "cauteloso",
  "jogadores": ["cauteloso", "aleatorio", "exigente", "impulsivo"] }
```

---

## 1. Requisitos

- **Python 3.11+** (testado com 3.12), ou **Docker**.

## 2. Como executar — local

```bash
# 1. criar e ativar um ambiente virtual
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

# 2. instalar as dependências
pip install -r requirements.txt

# 3. subir a API (porta 8080)
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

A API fica em `http://localhost:8080`.

- **Simular uma partida:**
  ```bash
  curl http://localhost:8080/jogo/simular
  ```
- **Documentação interativa (Swagger / OpenAPI):** abra
  `http://localhost:8080/docs` no navegador.
- **Reproduzir uma partida específica** (opcional): passe uma `seed`:
  ```bash
  curl "http://localhost:8080/jogo/simular?seed=42"
  ```

## 3. Como executar — Docker

```bash
docker compose up --build
# ou, sem compose:
# docker build -t desafio-bp . && docker run -p 8080:8080 desafio-bp
```

Depois, mesmos `curl` da seção anterior.

## 4. Como rodar os testes

```bash
pip install -r requirements-dev.txt
pytest -q
```

São 17 testes cobrindo as estratégias dos bots, as regras de jogada
(compra, aluguel, bônus de volta, eliminação), as condições de fim de jogo
(último de pé, timeout na rodada 1000, desempate) e o contrato HTTP.

---

## 5. Arquitetura

A regra central é: **o domínio do jogo não conhece o framework HTTP**. A engine
é Python puro e testável; o FastAPI é só uma casca fina por cima.

```
app/
├── main.py            # composition root: cria o FastAPI e registra as rotas
├── config.py          # constantes de regra + tabuleiro padrão (decisões em um só lugar)
├── api/               # camada HTTP (rotas + schemas Pydantic) — sem regra de jogo
│   ├── routes.py      #   GET /jogo/simular
│   └── schemas.py     #   SimulacaoResponse (alimenta o OpenAPI/Swagger)
├── services/
│   └── simulation.py  # caso de uso: monta a partida e traduz o resultado p/ DTO
└── domain/            # NÚCLEO puro, sem dependência de framework
    ├── models.py      #   Property, Player, MatchResult
    ├── board.py       #   monta as 20 propriedades
    ├── policies.py    #   estratégias de compra dos bots (padrão Strategy)
    ├── dice.py        #   dado com RNG injetável (determinismo nos testes)
    └── game.py        #   loop da partida e todas as regras
```

Pontos de design:

- **Padrão Strategy** para os bots (`policies.py`): cada comportamento é uma
  classe com a mesma interface, fácil de estender e testar isoladamente.
- **RNG injetável** (`dice.py` + `random.Random`): a mesma `seed` reproduz a
  partida inteira (ordem de turno, dado e a "moeda" do bot aleatório). É o que
  torna os testes determinísticos.
- **Camadas com dependência só para baixo:** `api → services → domain`. O
  domínio não importa nada de FastAPI.

## 6. Decisões de implementação (o enunciado deixa em aberto)

1. **Valores do tabuleiro:** o PDF não define custos/aluguéis. Foi definido um
   tabuleiro fixo de 20 propriedades em `app/config.py`, com aluguéis tanto
   acima quanto abaixo de 50 (para que o bot "exigente" realmente discrimine).
2. **Campo `jogadores`:** retorna os **4** jogadores ordenados por saldo
   (decrescente); eliminados (saldo negativo) ficam no fim. Bate com o exemplo
   do enunciado.
3. **Desempate na ordenação:** saldo decrescente; em caso de empate, vem
   primeiro quem tem a **menor ordem de turno** (jogou antes) — mesmo critério
   de desempate do timeout.
4. **Falência:** o jogador é eliminado quando o saldo fica **negativo** (< 0);
   com saldo 0 ele continua. Ao pagar um aluguel que não consegue cobrir, o
   valor cheio é transferido ao dono, o devedor vai a negativo e é eliminado, e
   suas propriedades voltam a ficar sem dono.
5. **Bônus de volta:** +100 ao **cruzar** a casa inicial do tabuleiro.

## 7. Cobertura dos requisitos da vaga

| Requisito | Onde aparece |
| --- | --- |
| Python 3 / código limpo | tipagem, dataclasses, separação em camadas |
| FastAPI + Swagger/OpenAPI | `app/api/`, `/docs` automático |
| Arquitetura REST | endpoint `GET /jogo/simular` com response model |
| Programação assíncrona | rota `async`* |
| Testes unitários e automatizados | `tests/` (pytest, RNG determinístico) |
| Docker | `Dockerfile` + `docker-compose.yml` |
| Git / documentação | este `COMMENTS.md` |

\* A simulação em si é CPU-bound e rápida, então a rota é `async` sem I/O
assíncrono forçado. Numa simulação pesada, o caminho natural seria delegar a um
threadpool ou a uma fila (ex.: SQS) — fora do escopo deste desafio.
