from luma.mcp import create_mcp_server


READ_TOOL_NAMES = {
    "get_self",
    "get_calendar",
    "list_events",
    "get_event",
    "list_event_guests",
    "get_guest",
    "list_people",
    "list_person_tags",
    "list_event_tags",
    "list_calendar_admins",
    "lookup_event",
    "lookup_entity",
    "list_event_coupons",
    "list_calendar_coupons",
    "list_ticket_types",
    "get_ticket_type",
    "list_membership_tiers",
    "list_webhooks",
    "get_webhook",
    "list_organization_admins",
    "list_organization_calendars",
    "list_organization_events",
    "list_upcoming_events",
    "event_ops_snapshot",
    "guest_snapshot",
}

MUTATION_TOOL_NAMES = {
    "create_event",
    "update_event",
    "send_invites",
    "add_host",
    "cancel_event",
    "approve_event",
    "reject_event",
    "delete_webhook",
    "create_webhook",
    "update_webhook",
}


def _tool_names() -> set[str]:
    server = create_mcp_server()
    return {tool.name for tool in server._tool_manager.list_tools()}


def test_default_registration_includes_read_tools_and_no_mutations(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-key")
    monkeypatch.delenv("LUMA_READ_ONLY", raising=False)
    monkeypatch.delenv("LUMA_ENABLE_WRITE_TOOLS", raising=False)

    names = _tool_names()

    assert READ_TOOL_NAMES <= names
    assert names.isdisjoint(MUTATION_TOOL_NAMES)


def test_read_only_false_alone_does_not_register_write_tools(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-key")
    monkeypatch.setenv("LUMA_READ_ONLY", "false")
    monkeypatch.delenv("LUMA_ENABLE_WRITE_TOOLS", raising=False)

    assert _tool_names().isdisjoint(MUTATION_TOOL_NAMES)


def test_enable_write_true_alone_does_not_register_write_tools(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-key")
    monkeypatch.delenv("LUMA_READ_ONLY", raising=False)
    monkeypatch.setenv("LUMA_ENABLE_WRITE_TOOLS", "true")

    assert _tool_names().isdisjoint(MUTATION_TOOL_NAMES)


def test_both_write_gates_do_not_register_missing_write_module(monkeypatch):
    monkeypatch.setenv("LUMA_API_KEY", "fake-key")
    monkeypatch.setenv("LUMA_READ_ONLY", "false")
    monkeypatch.setenv("LUMA_ENABLE_WRITE_TOOLS", "true")

    names = _tool_names()

    assert READ_TOOL_NAMES <= names
    assert names.isdisjoint(MUTATION_TOOL_NAMES)
