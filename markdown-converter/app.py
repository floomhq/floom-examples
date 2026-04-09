import markdown
from floom import app, save_artifact


@app.action
def convert(text: str) -> dict:
    """Convert Markdown text to HTML and save as a downloadable file."""
    html = markdown.markdown(text, extensions=["tables", "fenced_code"])
    page = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>body{{font-family:sans-serif;max-width:700px;margin:2em auto;padding:0 1em}}pre{{background:#f4f4f4;padding:1em;overflow-x:auto}}table{{border-collapse:collapse}}td,th{{border:1px solid #ddd;padding:8px}}</style></head><body>{html}</body></html>"
    save_artifact("output.html", page)
    return {"html": html}
