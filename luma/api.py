import os
from typing import Any

import httpx

LUMA_API_BASE = "https://api.lu.ma/public/v1"
API_KEY = os.environ.get("LUMA_API_KEY", "")
DEFAULT_TIMEZONE = os.environ.get("LUMA_TIMEZONE", "America/New_York")


async def make_luma_request(
    method: str,
    endpoint: str,
    params: dict[str, Any] | None = None,
    json_body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Make a request to the Luma API."""
    headers = {
        "x-luma-api-key": API_KEY,
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    if not API_KEY:
        return {"error": "LUMA_API_KEY environment variable is not set"}

    url = f"{LUMA_API_BASE}{endpoint}"

    async with httpx.AsyncClient() as client:
        if method.upper() == "GET":
            response = await client.get(
                url, headers=headers, params=params, timeout=30.0
            )
        else:
            response = await client.post(
                url, headers=headers, json=json_body, timeout=30.0
            )
        response.raise_for_status()
        return response.json()
