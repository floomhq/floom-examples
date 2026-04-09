import hashlib
from floom import app, remember, storage


@app.action
def shorten(url: str) -> dict:
    """Create a short code for a URL and track it."""
    short = hashlib.md5(url.encode()).hexdigest()[:6]
    remember(f"url:{short}", url)
    remember(f"clicks:{short}", 0)
    return {"short_code": short, "original_url": url}


@app.action(name="resolve")
def resolve_url(short_code: str) -> dict:
    """Look up the original URL and increment click count."""
    url = remember(f"url:{short_code}")
    if not url:
        return {"error": "Short code not found"}
    clicks = (remember(f"clicks:{short_code}") or 0) + 1
    remember(f"clicks:{short_code}", clicks)
    return {"original_url": url, "clicks": clicks}


@app.action(name="list_urls")
def list_all() -> dict:
    """List all shortened URLs with click counts."""
    keys = storage.list()
    urls = []
    for key in keys:
        if key.startswith("url:"):
            code = key[4:]
            urls.append({
                "short_code": code,
                "url": storage.get(key),
                "clicks": storage.get(f"clicks:{code}", default=0),
            })
    return {"urls": urls}
