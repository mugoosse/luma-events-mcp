import os
from dataclasses import dataclass


TRUE_VALUES = {"1", "true", "yes", "on"}
FALSE_VALUES = {"0", "false", "no", "off"}


def parse_bool_env(name: str, default: bool) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default

    value = raw.strip().lower()
    if value in TRUE_VALUES:
        return True
    if value in FALSE_VALUES:
        return False

    return default


@dataclass(frozen=True)
class LumaConfig:
    api_key: str
    api_base: str
    default_calendar_id: str | None
    read_only: bool
    enable_write_tools: bool

    @property
    def writes_enabled(self) -> bool:
        return (not self.read_only) and self.enable_write_tools


def get_config() -> LumaConfig:
    return LumaConfig(
        api_key=os.environ.get("LUMA_API_KEY", ""),
        api_base=os.environ.get("LUMA_API_BASE", "https://public-api.luma.com").rstrip(
            "/"
        ),
        default_calendar_id=os.environ.get("LUMA_DEFAULT_CALENDAR_ID") or None,
        read_only=parse_bool_env("LUMA_READ_ONLY", True),
        enable_write_tools=parse_bool_env("LUMA_ENABLE_WRITE_TOOLS", False),
    )
