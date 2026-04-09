import io
import qrcode
from floom import app, save_artifact


@app.action
def generate(text: str) -> dict:
    """Generate a QR code image from text or a URL."""
    img = qrcode.make(text)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    save_artifact("qr.png", buf.getvalue())
    return {"text": text, "format": "PNG"}
