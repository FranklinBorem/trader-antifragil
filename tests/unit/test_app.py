from fastapi.testclient import TestClient

from site_trader.web.app import create_app
from site_trader.web.config import Settings

ORIGIN = "https://exemplo.com.br"


def make_client(app_env: str = "production") -> TestClient:
    settings = Settings(_env_file=None, app_env=app_env, allowed_origins=ORIGIN)
    return TestClient(create_app(settings))


def test_health_responde_com_headers_de_seguranca() -> None:
    response = make_client().get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert "Referrer-Policy" in response.headers
    assert "default-src 'self'" in response.headers["Content-Security-Policy"]


def test_cors_aceita_apenas_origem_autorizada() -> None:
    client = make_client()

    allowed = client.get("/health", headers={"Origin": ORIGIN})
    denied = client.get("/health", headers={"Origin": "https://malicioso.com"})

    assert allowed.headers["access-control-allow-origin"] == ORIGIN
    assert "access-control-allow-origin" not in denied.headers


def test_curinga_no_cors_e_ignorado() -> None:
    assert Settings(_env_file=None, allowed_origins="*").cors_origins == []


def test_documentacao_so_existe_em_desenvolvimento() -> None:
    assert make_client().get("/docs").status_code == 404
    assert make_client("development").get("/docs").status_code == 200


def test_erro_interno_nao_vaza_detalhes() -> None:
    app = create_app(Settings(_env_file=None, app_env="production"))

    @app.get("/falha")
    def falha() -> None:
        raise RuntimeError("senha-do-banco")

    response = TestClient(app).get("/falha")

    assert response.status_code == 500
    assert response.json() == {"detail": "Erro interno."}
    assert "senha-do-banco" not in response.text
    assert response.headers["X-Content-Type-Options"] == "nosniff"
