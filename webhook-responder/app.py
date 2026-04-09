from floom import app, storage


@app.action
def receive(event_type: str, payload: dict) -> dict:
    """Receive a webhook event, store it, and return a confirmation."""
    events = storage.get("events", default=[])
    events.append({"type": event_type, "data": payload})
    storage.set("events", events)
    return {"status": "received", "event_type": event_type, "total_events": len(events)}


@app.action(name="list_events")
def list_events() -> dict:
    """List all stored webhook events."""
    events = storage.get("events", default=[])
    return {"events": events, "count": len(events)}


@app.action(name="clear_events")
def clear_events() -> dict:
    """Clear all stored events."""
    storage.delete("events")
    return {"status": "cleared"}
