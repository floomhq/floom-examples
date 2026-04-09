import requests
from floom import app, context, remember


@app.schedule("0 9 * * *", timezone="UTC")
@app.action
def digest() -> dict:
    """Fetch top stories from a news API and store a daily summary."""
    api_key = context.get_secret("NEWS_API_KEY")
    resp = requests.get(
        f"https://newsapi.org/v2/top-headlines?country=us&pageSize=5&apiKey={api_key}"
    )
    articles = resp.json().get("articles", [])

    stories = []
    for article in articles:
        stories.append({
            "title": article.get("title", ""),
            "url": article.get("url", ""),
            "source": article.get("source", {}).get("name", ""),
        })

    remember("last_digest", stories)
    return {"stories": stories, "count": len(stories)}


@app.action
def last_digest() -> dict:
    """Retrieve the most recently stored digest."""
    stories = remember("last_digest") or []
    return {"stories": stories, "count": len(stories)}
