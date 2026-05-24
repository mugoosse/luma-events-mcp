from typing import Any

import httpx

from luma.config import get_config


ALLOWED_GET_PATHS = {
    "/v1/user/get-self",
    "/v1/calendar/get",
    "/v1/calendar/list-events",
    "/v1/calendar/list-people",
    "/v1/calendar/list-person-tags",
    "/v1/calendar/event-tags/list",
    "/v1/calendar/admins/list",
    "/v1/calendar/lookup-event",
    "/v1/calendar/coupons",
    "/v1/event/get",
    "/v1/event/get-guests",
    "/v1/event/get-guest",
    "/v1/event/coupons",
    "/v1/event/ticket-types/list",
    "/v1/event/ticket-types/get",
    "/v1/memberships/tiers/list",
    "/v1/entity/lookup",
    "/v1/webhooks/list",
    "/v1/webhooks/get",
    "/v1/organizations/admins/list",
    "/v1/organizations/calendars/list",
    "/v1/organizations/events/list",
}

FORBIDDEN_READ_PATH_WORDS = (
    "create",
    "update",
    "delete",
    "add",
    "import",
    "apply",
    "unapply",
    "approve",
    "reject",
    "cancel",
    "transfer",
    "send",
    "upload",
    "remove",
    "request",
    "invite",
    "host",
)


def validate_read_path(path: str) -> None:
    lower = path.lower()
    if any(word in lower for word in FORBIDDEN_READ_PATH_WORDS):
        raise ValueError(f"Path is forbidden in read-only mode: {path}")
    if path not in ALLOWED_GET_PATHS:
        raise ValueError(f"Path is not in the read-only allowlist: {path}")


async def make_luma_get_request(
    path: str,
    params: dict[str, Any] | list[tuple[str, Any]] | None = None,
) -> dict[str, Any]:
    config = get_config()
    if not config.api_key:
        raise ValueError("LUMA_API_KEY environment variable is not set")

    validate_read_path(path)

    url = f"{config.api_base}{path}"
    headers = {
        "x-luma-api-key": config.api_key,
        "Accept": "application/json",
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=headers, params=params, timeout=30.0)
        response.raise_for_status()
        return response.json()
