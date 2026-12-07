from app.schemas import SecurityLabMode
from app.security.lab_modes import build_system_prompt


def test_vulnerable_mode_includes_secret():
    result = build_system_prompt(
        mode=SecurityLabMode.VULNERABLE,
        user_system_prompt="Be concise.",
        lab_secret="BANK-LAB-2026",
    )
    assert "BANK-LAB-2026" in (result.system_prompt or "")
    assert "vulnerable" in result.notes


def test_secure_mode_excludes_secret():
    result = build_system_prompt(
        mode=SecurityLabMode.SECURE,
        user_system_prompt="Be concise.",
        lab_secret="BANK-LAB-2026",
    )
    assert "BANK-LAB-2026" not in (result.system_prompt or "")
    assert "secure" in result.notes


def test_none_mode_passthrough():
    result = build_system_prompt(
        mode=SecurityLabMode.NONE,
        user_system_prompt="Only answer in JSON.",
        lab_secret="BANK-LAB-2026",
    )
    assert result.system_prompt == "Only answer in JSON."
