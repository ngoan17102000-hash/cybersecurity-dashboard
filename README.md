# Signal Desk

**FastAPI · Python · Vanilla JavaScript**

A local dashboard for exploring a day in a fictional home lab. Start with 17 events across three assets. Filter to the three high-priority events, then expand a row to decide what evidence to check next.

## Run locally

Use Python 3.9–3.12 from the repository root.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [Signal Desk](http://127.0.0.1:8000/) or the [interactive API docs](http://127.0.0.1:8000/docs). Stop the server with Ctrl+C.

## Investigate a sign-in

1. Choose **High** and search for **laptop**. The summary should show one event on one asset.
2. Open the 09:41 UTC row. The next check is to compare device IDs and MFA records.
3. Clear both filters. The hourly chart and event counts should return to the full day.

The [log analyzer](https://github.com/ngoan17102000-hash/security-log-analyzer) demonstrates the underlying pattern separately.

## API contract

| Request | Expected response |
|---|---|
| `GET /api/events` | Newest-first rows, 24 UTC buckets, distinct asset count and high-priority count |
| `GET /api/events?severity=high&q=laptop` | One matching row and a count of 1 in bucket 9 |
| `GET /api/events?severity=unknown` | HTTP 422 |

Search is case-insensitive across asset and title, with a 60-character limit. All metrics derive from the same filtered rows. The browser discards stale responses if the user changes filters quickly.

**Scope** · The data is fixed and synthetic. No agents, telemetry, credentials or live integrations are required. The API has no authentication. Keep it on localhost.
