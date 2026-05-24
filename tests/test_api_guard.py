import asyncio

import pytest

from luma.api import ALLOWED_GET_PATHS, make_luma_get_request, validate_read_path


DISALLOWED_MUTATION_PATHS = (
    "/v1/event/create",
    "/v1/event/update",
    "/v1/event/send-invites",
    "/v1/event/add-host",
    "/v1/event/cancel",
    "/v1/calendar/import-people",
    "/v1/webhooks/delete",
    "/v1/images/create-upload-url",
)


def test_allowed_read_paths_pass_validation():
    for path in ALLOWED_GET_PATHS:
        validate_read_path(path)


def test_disallowed_mutation_paths_fail_validation():
    for path in DISALLOWED_MUTATION_PATHS:
        with pytest.raises(ValueError):
            validate_read_path(path)


def test_forbidden_mutation_words_fail_validation():
    for word in ("create", "transfer", "invite", "host", "request"):
        with pytest.raises(ValueError):
            validate_read_path(f"/v1/calendar/{word}/example")


def test_fake_api_key_not_in_validation_exception(monkeypatch):
    fake_key = "fake-secret-luma-key"
    monkeypatch.setenv("LUMA_API_KEY", fake_key)

    with pytest.raises(ValueError) as exc_info:
        validate_read_path("/v1/event/create")

    assert fake_key not in str(exc_info.value)


def test_disallowed_path_raises_before_http_client(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-secret-luma-key")

    def fail_if_created():
        pytest.fail("HTTP client should not be created for a disallowed path")

    monkeypatch.setattr("luma.api.httpx.AsyncClient", fail_if_created)

    with pytest.raises(ValueError):
        asyncio.run(make_luma_get_request("/v1/event/create"))


def test_make_luma_get_request_uses_get(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-secret-luma-key")
    monkeypatch.setenv("LUMA_API_BASE", "https://example.test")
    calls = []

    class FakeResponse:
        def raise_for_status(self):
            return None

        def json(self):
            return {"ok": True}

    class FakeAsyncClient:
        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, traceback):
            return None

        async def get(self, url, headers, params, timeout):
            calls.append(
                {
                    "url": url,
                    "headers": headers,
                    "params": params,
                    "timeout": timeout,
                }
            )
            return FakeResponse()

    monkeypatch.setattr("luma.api.httpx.AsyncClient", FakeAsyncClient)

    result = asyncio.run(
        make_luma_get_request("/v1/event/get", params={"id": "evt_123"})
    )

    assert result == {"ok": True}
    assert calls == [
        {
            "url": "https://example.test/v1/event/get",
            "headers": {
                "x-luma-api-key": "fake-secret-luma-key",
                "Accept": "application/json",
            },
            "params": {"id": "evt_123"},
            "timeout": 30.0,
        }
    ]
