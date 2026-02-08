from pydantic import BaseModel


class Guest(BaseModel):
    """A guest to invite to an event."""

    email: str
    name: str | None = None


class GeoAddress(BaseModel):
    """A location for an event."""

    type: str = "google"
    place_id: str | None = None
    description: str | None = None
