#Teste de integração 
from __future__ import annotations
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
NOMES_VALIDOS = {"impulsivo", "exigente", "cauteloso", "aleatorio"}


def test_simular_retorna_200_e_contrato_correto():
    resp = client.get("/jogo/simular")
    assert resp.status_code == 200

    corpo = resp.json()
    assert set(corpo.keys()) == {"vencedor", "jogadores"}
    assert corpo["vencedor"] in NOMES_VALIDOS
    assert corpo["vencedor"] in corpo["jogadores"]
    assert len(corpo["jogadores"]) == 4
    assert set(corpo["jogadores"]) == NOMES_VALIDOS


def test_seed_torna_a_partida_reproduzivel():
    a = client.get("/jogo/simular?seed=42").json()
    b = client.get("/jogo/simular?seed=42").json()
    assert a == b


def test_seeds_diferentes_podem_dar_resultados_diferentes():
    # Não é garantia absoluta, mas com seeds bem distintas o ranking varia.
    resultados = {
        tuple(client.get(f"/jogo/simular?seed={s}").json()["jogadores"])
        for s in range(20)
    }
    assert len(resultados) > 1
