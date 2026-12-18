"""Criação da aplicação FastAPI: segurança, erros e healthcheck."""

import logging
from collections.abc import Awaitable, Callable

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from site_trader.web.config import Settings

logger = logging.getLogger(__name__)

SECURITY_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "strict-origin-when-cross-origin",
}
CSP = (
    "default-src 'self'; base-uri 'self'; object-src 'none'; "
    "frame-ancestors 'none'; form-action 'self'"
)
DOCS_PATHS = {"/docs", "/redoc"}


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    production = settings.is_production

    app = FastAPI(
        title="Trader Antifragil",
        # A documentação interativa só existe em desenvolvimento.
        docs_url=None if production else "/docs",
        redoc_url=None if production else "/redoc",
        openapi_url=None if production else "/openapi.json",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )

    # Registrado depois do CORS para ficar por fora e cobrir todas as respostas.
    @app.middleware("http")
    async def secure_responses(
        request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        try:
            response = await call_next(request)
        except Exception:
            # O detalhe vai para o log do servidor, nunca para o usuário.
            logger.exception("Erro não tratado em %s", request.url.path)
            response = JSONResponse({"detail": "Erro interno."}, status_code=500)

        response.headers.update(SECURITY_HEADERS)
        # O Swagger usa scripts externos, que a CSP bloquearia em desenvolvimento.
        if production or request.url.path not in DOCS_PATHS:
            response.headers["Content-Security-Policy"] = CSP
        if production:
            response.headers["Strict-Transport-Security"] = "max-age=31536000"
        return response

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
