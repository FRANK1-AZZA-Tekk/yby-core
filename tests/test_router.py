from app.router import RouteDecision, heuristic_route, llm_route
from app.settings import Settings


def test_heuristic_firmware():
    d = heuristic_route("Compile o firmware do esp32 com platformio")
    assert d.route == "firmware"
    assert d.allow_cloud is False


def test_heuristic_research():
    d = heuristic_route("Pesquise o preço do T-Watch")
    assert d.route == "research"
    assert d.allow_cloud is True


def test_heuristic_memory_sensitive_words():
    d = heuristic_route("Guarde na memória meu token privado")
    assert d.route == "memory"
    assert d.sensitive is True
    assert d.allow_cloud is False


def test_route_decision_validation():
    d = RouteDecision.model_validate(
        {
            "route": "knowledge",
            "sensitive": False,
            "needs_tools": True,
            "allow_cloud": True,
            "reason": "docs",
        }
    )
    assert d.route == "knowledge"


def test_llm_route_heuristic_mode(monkeypatch):
    monkeypatch.setenv("YBY_ROUTER_MODE", "heuristic")
    settings = Settings(yby_allow_cloud=False, yby_private_mode=True)
    d = llm_route("pesquise na web", settings=settings)
    assert d.route == "research"
    assert d.allow_cloud is False
