"""Read-only event explorer for a fictional home lab."""
from pathlib import Path
from typing import Optional
from enum import Enum

from fastapi import FastAPI, Query
from fastapi.responses import FileResponse

app = FastAPI(title="Signal Desk", version="1.0")


class Severity(str, Enum):
    high = "high"
    medium = "medium"
    low = "low"


# UTC hour, minute, event label, asset, severity, recommended follow-up
DATA = [
    (1, 12, "Backup completed", "vault", "low", "Confirm the latest restore test."),
    (3, 41, "Update pending", "laptop", "medium", "Check the maintenance window."),
    (5, 5, "New device joined", "router", "medium", "Compare against the asset inventory."),
    (6, 4, "Session expired", "laptop", "low", "Check the configured idle timeout."),
    (8, 54, "Backup delayed", "vault", "medium", "Review free space and the job queue."),
    (9, 41, "Sign-in after repeated failures", "laptop", "high", "Compare device IDs and MFA records."),
    (9, 48, "Role changed", "vault", "high", "Confirm the change with the service owner."),
    (10, 15, "Policy refreshed", "router", "low", "Check the expected policy version."),
    (12, 10, "Update installed", "laptop", "low", "Confirm the installed build."),
    (12, 19, "Device disconnected", "router", "low", "Compare with the maintenance schedule."),
    (13, 31, "Backup resumed", "vault", "low", "Check that the job finished."),
    (14, 18, "Clock drift", "router", "medium", "Review time synchronization status."),
    (16, 10, "New session", "laptop", "low", "Verify the device is recognized."),
    (17, 25, "Storage nearly full", "vault", "medium", "Review the retention policy."),
    (18, 21, "Policy changed", "router", "high", "Match the policy diff to an approved change."),
    (18, 54, "Backup verified", "vault", "low", "Record the verification result."),
    (21, 20, "Session closed", "laptop", "low", "Confirm expected session duration."),
]


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.get("/api/events")
def events(severity: Optional[Severity] = None, q: str = Query("", max_length=60)):
    """Match an asset or event title and recompute all aggregates."""
    rows = []
    hours = [0] * 24
    for hour, minute, title, asset, level, action in reversed(DATA):
        if severity and severity != level:
            continue
        if q.strip().casefold() not in f"{asset} {title}".casefold():
            continue
        hours[hour] += 1
        rows.append(dict(time=f"{hour:02}:{minute:02}", title=title,
                         asset=asset, severity=level, action=action))
    return dict(rows=rows, hourly=hours, assets=len({r["asset"] for r in rows}),
                high=sum(r["severity"] == "high" for r in rows))
