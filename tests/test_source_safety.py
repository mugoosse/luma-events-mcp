from pathlib import Path


READ_ONLY_MODULES = (
    Path("luma/api.py"),
    Path("luma/read_tools.py"),
    Path("luma/mcp.py"),
)

FORBIDDEN_SOURCE_STRINGS = (
    ".post(",
    '"POST"',
    "'POST'",
    "json_body",
    "/event/create",
    "/event/update",
    "/event/send-invites",
    "/event/add-host",
    "/event/cancel",
    "/calendar/import-people",
    "/webhooks/delete",
    "/images/create-upload-url",
    "event_api_id",
)

GENERIC_TOOL_NAMES = (
    "def request(",
    "def call_api(",
    "def fetch_path(",
    "def make_request(",
)


def test_read_only_modules_have_no_default_write_surface():
    for path in READ_ONLY_MODULES:
        text = path.read_text()
        hits = [value for value in FORBIDDEN_SOURCE_STRINGS if value in text]
        assert hits == []


def test_no_generic_arbitrary_request_tool_names():
    for path in Path("luma").glob("*.py"):
        text = path.read_text()
        hits = [value for value in GENERIC_TOOL_NAMES if value in text]
        assert hits == []
