"""Read-only Luma API tools."""

from datetime import datetime, timezone
from typing import Any

from luma.api import make_luma_get_request
from luma.config import get_config
from luma.mcp_utils import mcp_tool


def _params(**kwargs: Any) -> dict[str, Any]:
    return {key: value for key, value in kwargs.items() if value is not None}


def _calendar_id(value: str | None) -> str | None:
    if value is not None:
        return value
    return get_config().default_calendar_id


@mcp_tool()
async def get_self() -> dict[str, Any]:
    """Get the authenticated Luma user."""
    return await make_luma_get_request("/v1/user/get-self")


@mcp_tool()
async def get_calendar(calendar_id: str | None = None) -> dict[str, Any]:
    """Get a calendar by ID, or the configured default calendar when set."""
    return await make_luma_get_request(
        "/v1/calendar/get",
        params=_params(calendar_id=_calendar_id(calendar_id)),
    )


@mcp_tool()
async def list_events(
    after: str | None = None,
    before: str | None = None,
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 50,
    status: str | None = "approved",
    sort_column: str | None = None,
    sort_direction: str | None = None,
    platforms: list[str] | None = None,
    calendar_id: str | None = None,
) -> dict[str, Any]:
    """List calendar events with optional date, pagination, status, and sort filters."""
    return await make_luma_get_request(
        "/v1/calendar/list-events",
        params=_params(
            after=after,
            before=before,
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
            status=status,
            sort_column=sort_column,
            sort_direction=sort_direction,
            platforms=platforms,
            calendar_id=_calendar_id(calendar_id),
        ),
    )


@mcp_tool()
async def get_event(event_id: str) -> dict[str, Any]:
    """Get details for a Luma event."""
    return await make_luma_get_request("/v1/event/get", params={"id": event_id})


@mcp_tool()
async def list_event_guests(
    event_id: str,
    approval_status: str | None = None,
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
    sort_column: str | None = None,
    sort_direction: str | None = None,
) -> dict[str, Any]:
    """List guests for an event."""
    return await make_luma_get_request(
        "/v1/event/get-guests",
        params=_params(
            event_id=event_id,
            approval_status=approval_status,
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
            sort_column=sort_column,
            sort_direction=sort_direction,
        ),
    )


@mcp_tool()
async def get_guest(
    event_id: str,
    id: str | None = None,
    email: str | None = None,
    proxy_key: str | None = None,
) -> dict[str, Any]:
    """Get a single event guest by ID, email, or proxy key."""
    if id is None and email is None and proxy_key is None:
        raise ValueError("Provide at least one of id, email, or proxy_key")

    return await make_luma_get_request(
        "/v1/event/get-guest",
        params=_params(event_id=event_id, id=id, email=email, proxy_key=proxy_key),
    )


@mcp_tool()
async def list_people(
    query: str | None = None,
    tags: list[str] | None = None,
    calendar_membership_tier_id: str | None = None,
    member_status: str | None = None,
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
    sort_column: str | None = None,
    sort_direction: str | None = None,
    calendar_id: str | None = None,
) -> dict[str, Any]:
    """List people for a calendar with optional query, tag, membership, and sort filters."""
    return await make_luma_get_request(
        "/v1/calendar/list-people",
        params=_params(
            query=query,
            tags=tags,
            calendar_membership_tier_id=calendar_membership_tier_id,
            member_status=member_status,
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
            sort_column=sort_column,
            sort_direction=sort_direction,
            calendar_id=_calendar_id(calendar_id),
        ),
    )


@mcp_tool()
async def list_person_tags() -> dict[str, Any]:
    """List person tags for the authenticated calendar scope."""
    return await make_luma_get_request("/v1/calendar/list-person-tags")


@mcp_tool()
async def list_event_tags() -> dict[str, Any]:
    """List event tags for the authenticated calendar scope."""
    return await make_luma_get_request("/v1/calendar/event-tags/list")


@mcp_tool()
async def list_calendar_admins() -> dict[str, Any]:
    """List calendar admins for the authenticated calendar scope."""
    return await make_luma_get_request("/v1/calendar/admins/list")


@mcp_tool()
async def lookup_event(
    platform: str | None = None,
    url: str | None = None,
    event_id: str | None = None,
) -> dict[str, Any]:
    """Look up whether an event already exists on a calendar."""
    if platform is None and url is None and event_id is None:
        raise ValueError("Provide at least one of platform, url, or event_id")

    return await make_luma_get_request(
        "/v1/calendar/lookup-event",
        params=_params(platform=platform, url=url, event_id=event_id),
    )


@mcp_tool()
async def lookup_entity(slug: str) -> dict[str, Any]:
    """Look up a calendar or event entity by slug."""
    return await make_luma_get_request("/v1/entity/lookup", params={"slug": slug})


@mcp_tool()
async def list_event_coupons(
    event_id: str,
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
) -> dict[str, Any]:
    """List coupons for an event."""
    return await make_luma_get_request(
        "/v1/event/coupons",
        params=_params(
            event_id=event_id,
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
        ),
    )


@mcp_tool()
async def list_calendar_coupons(
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
) -> dict[str, Any]:
    """List coupons for the authenticated calendar scope."""
    return await make_luma_get_request(
        "/v1/calendar/coupons",
        params=_params(
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
        ),
    )


@mcp_tool()
async def list_ticket_types(
    event_id: str,
    include_hidden: bool = False,
) -> dict[str, Any]:
    """List ticket types for an event."""
    return await make_luma_get_request(
        "/v1/event/ticket-types/list",
        params={"event_id": event_id, "include_hidden": include_hidden},
    )


@mcp_tool()
async def get_ticket_type(event_ticket_type_id: str) -> dict[str, Any]:
    """Get a single event ticket type."""
    return await make_luma_get_request(
        "/v1/event/ticket-types/get",
        params={"event_ticket_type_id": event_ticket_type_id},
    )


@mcp_tool()
async def list_membership_tiers(
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
) -> dict[str, Any]:
    """List membership tiers for the authenticated calendar scope."""
    return await make_luma_get_request(
        "/v1/memberships/tiers/list",
        params=_params(
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
        ),
    )


@mcp_tool()
async def list_webhooks(
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
) -> dict[str, Any]:
    """List configured webhooks."""
    return await make_luma_get_request(
        "/v1/webhooks/list",
        params=_params(
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
        ),
    )


@mcp_tool()
async def get_webhook(webhook_id: str) -> dict[str, Any]:
    """Get a configured webhook by ID."""
    return await make_luma_get_request("/v1/webhooks/get", params={"id": webhook_id})


@mcp_tool()
async def list_organization_admins() -> dict[str, Any]:
    """List organization admins for the authenticated organization scope."""
    return await make_luma_get_request("/v1/organizations/admins/list")


@mcp_tool()
async def list_organization_calendars(
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
) -> dict[str, Any]:
    """List organization calendars."""
    return await make_luma_get_request(
        "/v1/organizations/calendars/list",
        params=_params(
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
        ),
    )


@mcp_tool()
async def list_organization_events(
    after: str | None = None,
    before: str | None = None,
    pagination_cursor: str | None = None,
    pagination_limit: int | None = 100,
    sort_direction: str | None = None,
) -> dict[str, Any]:
    """List organization events."""
    return await make_luma_get_request(
        "/v1/organizations/events/list",
        params=_params(
            after=after,
            before=before,
            pagination_cursor=pagination_cursor,
            pagination_limit=pagination_limit,
            sort_direction=sort_direction,
        ),
    )


@mcp_tool()
async def list_upcoming_events(
    limit: int = 20,
    calendar_id: str | None = None,
) -> dict[str, Any]:
    """List upcoming approved events from the current UTC timestamp."""
    after = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    return await list_events(
        after=after,
        pagination_limit=limit,
        status="approved",
        calendar_id=calendar_id,
    )


@mcp_tool()
async def event_ops_snapshot(event_id: str) -> dict[str, Any]:
    """Get an event operations snapshot using read-only endpoints."""
    event = await get_event(event_id)
    guests = await list_event_guests(event_id)
    ticket_types = await list_ticket_types(event_id)
    coupons = await list_event_coupons(event_id)

    return {
        "event": event,
        "guests": guests,
        "ticket_types": ticket_types,
        "coupons": coupons,
    }


@mcp_tool()
async def guest_snapshot(
    event_id: str,
    pagination_limit: int = 100,
) -> dict[str, Any]:
    """Get a read-only guest snapshot for an event."""
    guests = await list_event_guests(event_id, pagination_limit=pagination_limit)
    return {"guests": guests}
