# Floom Examples

Example apps for [Floom Docker](https://docker.floom.dev). Each subdirectory is a self-contained app with a `floom.json` manifest that can be deployed in one click from the Hub.

## Apps

- [`ai-summarizer/`](./ai-summarizer/) — Summarize any text into 2-3 sentences using Gemini.
- [`csv-stats/`](./csv-stats/) — Upload CSV text and get summary statistics plus a cleaned CSV download.
- [`daily-digest/`](./daily-digest/) — Fetch top news headlines on a cron schedule and store the summary.
- [`expense-tracker/`](./expense-tracker/) — Log expenses with categories and query them. Uses SQLite for persistent storage.
- [`invoice-generator/`](./invoice-generator/) — Generate a simple invoice payload with tax and total (demo data only).
- [`markdown-converter/`](./markdown-converter/) — Convert Markdown text to styled HTML with a downloadable file.
- [`qr-generator/`](./qr-generator/) — Generate a QR code image from any text or URL.
- [`text-analyzer/`](./text-analyzer/) — Count words, find top terms, and run simple keyword sentiment analysis.
- [`unit-converter/`](./unit-converter/) — Convert temperatures and distances between common units.
- [`url-shortener/`](./url-shortener/) — Shorten URLs, resolve them, and track click counts.
- [`visit-counter/`](./visit-counter/) — Greet visitors and persist visit counts. Includes a leaderboard.
- [`weather-lookup/`](./weather-lookup/) — Fetch current weather for any city using WeatherAPI.
- [`webhook-responder/`](./webhook-responder/) — Receive webhook events, store them, and list or clear the event log.

## Deploy one

From the Floom Hub, click any example card. Or POST to the import API:

```bash
curl -X POST https://docker.floom.dev/api/apps/import/github \
  -H 'Content-Type: application/json' \
  -d '{"repo":"floomhq/floom-examples","path":"qr-generator"}'
```
