"""
MCP Server for Luma Events API.

Provides tools to create, get, and update Luma events.
Requires LUMA_API_KEY environment variable to be set.
"""

import os
from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel


MCP_TRANSPORT = os.environ.get("MCP_TRANSPORT", "stdio")


class Guest(BaseModel):
    """A guest to invite to an event."""

    email: str
    name: str | None = None


class GeoAddress(BaseModel):
    """A location for an event."""

    address: str | None = None
    city: str | None = None
    region: str | None = None
    country: str | None = None
    city_state: str | None = None
    full_address: str | None = None
    google_maps_place_id: str | None = None
    apple_maps_place_id: str | None = None
    description: str | None = None


# Initialize FastMCP server
mcp = FastMCP("luma-events")

# Constants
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
        try:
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
        except httpx.HTTPStatusError as e:
            return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def create_event(
    name: str,
    start_at: str,
    location: GeoAddress,
    end_at: str | None = None,
    description: str | None = None,
    cover_url: str | None = None,
) -> dict[str, Any]:
    """Create a new Luma event.

    Args:
        name: The title of the event
        start_at: Start time in ISO 8601 format (e.g., "2024-12-31T23:59:00Z")
        location: Event location with place_id (Google Maps) and optional description
        end_at: End time in ISO 8601 format (optional)
        description: Event description (optional)
        cover_url: URL for the event cover image (optional)

    Returns:
        The created event data or an error message
    """
    payload: dict[str, Any] = {
        "name": name,
        "start_at": start_at,
        "timezone": DEFAULT_TIMEZONE,
        "require_rsvp_approval": True,
        "geo_address_json": location.model_dump(exclude_none=True),
    }

    if end_at:
        payload["end_at"] = end_at
    if description:
        payload["description"] = description
    if cover_url:
        payload["cover_url"] = cover_url

    return await make_luma_request("POST", "/event/create", json_body=payload)


@mcp.tool()
async def get_event(event_id: str) -> dict[str, Any]:
    """Get details about a Luma event.

    Args:
        event_id: The unique identifier of the event (e.g., "evt-ABC123")

    Returns:
        The event data or an error message
    """
    return await make_luma_request("GET", "/event/get", params={"api_id": event_id})


@mcp.tool()
async def update_event(
    event_id: str,
    name: str | None = None,
    description: str | None = None,
    start_at: str | None = None,
    end_at: str | None = None,
    cover_url: str | None = None,
    location: GeoAddress | None = None,
) -> dict[str, Any]:
    """Update an existing Luma event.

    Args:
        event_id: The unique identifier of the event to update (api_id)
        name: New title for the event (optional)
        description: New description for the event (optional)
        start_at: New start time in ISO 8601 format (optional)
        end_at: New end time in ISO 8601 format (optional)
        cover_url: New URL for the event cover image (optional)
        location: New event location (optional)

    Returns:
        The updated event data or an error message
    """
    payload: dict[str, Any] = {"api_id": event_id}

    if name is not None:
        payload["name"] = name
    if description is not None:
        payload["description"] = description
    if start_at is not None:
        payload["start_at"] = start_at
    if end_at is not None:
        payload["end_at"] = end_at
    if cover_url is not None:
        payload["cover_url"] = cover_url
    if location is not None:
        payload["geo_address_json"] = location.model_dump(exclude_none=True)

    return await make_luma_request("POST", "/event/update", json_body=payload)


@mcp.tool()
async def list_events() -> dict[str, Any]:
    """List all events for the default calendar.

    Returns:
        List of events or an error message
    """
    return await make_luma_request("GET", "/calendar/list-events")


@mcp.tool()
async def get_guests(event_id: str) -> dict[str, Any]:
    """Get all guests for a Luma event.

    Args:
        event_id: The unique identifier of the event (e.g., "evt-ABC123")

    Returns:
        List of guests or an error message
    """
    return await make_luma_request(
        "GET", "/event/get-guests", params={"event_api_id": event_id}
    )


@mcp.tool()
async def get_guest(event_id: str, guest_id: str) -> dict[str, Any]:
    """Get a specific guest for a Luma event.

    Args:
        event_id: The unique identifier of the event (e.g., "evt-ABC123")
        guest_id: The unique identifier of the guest

    Returns:
        Guest data or an error message
    """
    return await make_luma_request(
        "GET",
        "/event/get-guest",
        params={"event_api_id": event_id, "guest_api_id": guest_id},
    )


@mcp.tool()
async def send_invites(event_id: str, guests: list[Guest]) -> dict[str, Any]:
    """Send invites to guests for a Luma event.

    Args:
        event_id: The unique identifier of the event (e.g., "evt-ABC123")
        guests: List of Guest objects with email (required) and name (optional)

    Returns:
        Result of sending invites or an error message
    """
    return await make_luma_request(
        "POST",
        "/event/send-invites",
        json_body={
            "event_api_id": event_id,
            "guests": [g.model_dump(exclude_none=True) for g in guests],
        },
    )


@mcp.tool()
async def add_host(
    event_id: str, email: str, name: str | None = None
) -> dict[str, Any]:
    """Add a host to a Luma event.

    Args:
        event_id: The unique identifier of the event (e.g., "evt-ABC123")
        email: Email address of the host to add
        name: Name of the host (ignored if they already have a Luma profile)

    Returns:
        Result of adding host or an error message
    """
    payload: dict[str, Any] = {"event_api_id": event_id, "email": email}
    if name:
        payload["name"] = name
    return await make_luma_request("POST", "/event/add-host", json_body=payload)


@mcp.tool()
async def get_all_past_guests() -> list[Guest]:
    """Get all unique guests from all past events.

    Returns:
        De-duplicated list of Guest objects (by email)
    """
    from datetime import datetime, timezone

    # Get all events
    events_response = await make_luma_request("GET", "/calendar/list-events")
    if "error" in events_response:
        return []

    entries = events_response.get("entries", [])
    now = datetime.now(timezone.utc)
    guests_by_email: dict[str, Guest] = {}

    for entry in entries:
        event = entry.get("event", {})
        event_id = entry.get("api_id")
        start_at = event.get("start_at")

        if not event_id or not start_at:
            continue

        # Parse event start time and check if it's in the past
        try:
            event_time = datetime.fromisoformat(start_at.replace("Z", "+00:00"))
            if event_time >= now:
                continue
        except ValueError:
            continue

        # Get guests for this past event
        guests_response = await make_luma_request(
            "GET", "/event/get-guests", params={"event_api_id": event_id}
        )

        if "error" not in guests_response:
            for guest_entry in guests_response.get("entries", []):
                guest_data = guest_entry.get("guest", {})
                email = guest_data.get("email")
                if email and email not in guests_by_email:
                    guests_by_email[email] = Guest(
                        email=email,
                        name=guest_data.get("name"),
                    )

    return list(guests_by_email.values())


def run_mcp_server():
    mcp.run(transport=MCP_TRANSPORT)
