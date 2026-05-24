from luma.config import get_config, parse_bool_env


def test_default_config_is_read_only(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-key")
    monkeypatch.delenv("LUMA_READ_ONLY", raising=False)
    monkeypatch.delenv("LUMA_ENABLE_WRITE_TOOLS", raising=False)
    monkeypatch.delenv("LUMA_API_BASE", raising=False)
    monkeypatch.delenv("LUMA_DEFAULT_CALENDAR_ID", raising=False)

    config = get_config()

    assert config.api_key == "fake-key"
    assert config.api_base == "https://public-api.luma.com"
    assert config.default_calendar_id is None
    assert config.read_only is True
    assert config.enable_write_tools is False
    assert config.writes_enabled is False


def test_parse_bool_env_accepts_documented_values(monkeypatch):
    for raw in ("1", "true", "yes", "on"):
        monkeypatch.setenv("BOOL_VALUE", raw)
        assert parse_bool_env("BOOL_VALUE", False) is True

    for raw in ("0", "false", "no", "off"):
        monkeypatch.setenv("BOOL_VALUE", raw)
        assert parse_bool_env("BOOL_VALUE", True) is False


def test_writes_enabled_requires_both_gates(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-key")

    monkeypatch.setenv("LUMA_READ_ONLY", "false")
    monkeypatch.delenv("LUMA_ENABLE_WRITE_TOOLS", raising=False)
    assert get_config().writes_enabled is False

    monkeypatch.setenv("LUMA_READ_ONLY", "true")
    monkeypatch.setenv("LUMA_ENABLE_WRITE_TOOLS", "true")
    assert get_config().writes_enabled is False

    monkeypatch.setenv("LUMA_READ_ONLY", "false")
    monkeypatch.setenv("LUMA_ENABLE_WRITE_TOOLS", "true")
    assert get_config().writes_enabled is True


def test_invalid_bool_values_fail_closed(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-key")
    monkeypatch.setenv("LUMA_READ_ONLY", "maybe")
    monkeypatch.setenv("LUMA_ENABLE_WRITE_TOOLS", "definitely")

    config = get_config()

    assert config.read_only is True
    assert config.enable_write_tools is False
    assert config.writes_enabled is False
