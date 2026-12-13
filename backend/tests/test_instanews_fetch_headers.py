from app.api.instanews import _fetch_headers


def test_bypass_token_only_travels_to_instanews(monkeypatch) -> None:
    monkeypatch.setenv("INSTANEWS_BYPASS_TOKEN", "secreto")
    assert _fetch_headers("www.instanews.news")["x-instanews-bypass"] == "secreto"
    assert _fetch_headers("instanews.news")["x-instanews-bypass"] == "secreto"
    for host in ("drive.google.com", "35.208.173.60", "instanews.news.evil.example"):
        assert "x-instanews-bypass" not in _fetch_headers(host)
