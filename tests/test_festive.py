from datetime import date

from app import festive


def test_victory_theme_only_on_its_days(monkeypatch):
    monkeypatch.delenv("FESTIVE_FORCE", raising=False)
    assert festive.current(date(2026, 12, 15)) is None
    assert festive.current(date(2026, 12, 16))["key"] == "victory"
    assert festive.current(date(2026, 12, 17))["key"] == "victory"
    assert festive.current(date(2026, 12, 18)) is None


def test_force_switch(monkeypatch):
    monkeypatch.setenv("FESTIVE_FORCE", "off")
    assert festive.current(date(2026, 12, 16)) is None
    monkeypatch.setenv("FESTIVE_FORCE", "victory")
    assert festive.current(date(2027, 3, 1))["key"] == "victory"
    assert "festive-banner" in festive.banner(festive.current())
