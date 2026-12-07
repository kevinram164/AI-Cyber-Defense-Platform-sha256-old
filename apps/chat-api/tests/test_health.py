import pytest
from httpx import ASGITransport, AsyncClient

from app.main import create_app


class FakeOllama:
    async def health(self) -> bool:
        return True

    async def aclose(self) -> None:
        return None


@pytest.mark.asyncio
async def test_healthz_and_readyz():
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        async with app.router.lifespan_context(app):
            app.state.ollama = FakeOllama()
            health = await client.get("/healthz")
            assert health.status_code == 200
            assert health.json()["status"] == "ok"
            assert "X-Request-ID" in health.headers

            ready = await client.get("/readyz")
            assert ready.status_code == 200
            assert ready.json()["ollama"] is True
