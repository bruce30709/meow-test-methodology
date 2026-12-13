"""Leave-One-Out behavioral visit anomaly detector and CSV parser matching lib/visits-anomaly.ts."""

from __future__ import annotations

import csv
import io
import math
from datetime import datetime
from typing import Any

from .guardrails import OFFICIAL_DISCLAIMER_ART35


def _parse_iso_ts(raw: str) -> float | None:
    s = raw.strip()
    if not s:
        return None
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(s).timestamp()
    except ValueError:
        return None


def parse_visits_csv(csv_text: str) -> dict[str, Any]:
    cleaned = csv_text.lstrip("\ufeff").strip()
    if not cleaned:
        return {"rows": [], "deduped_count": 0}

    reader = csv.DictReader(io.StringIO(cleaned))
    raw_rows: list[dict[str, Any]] = []
    for row in reader:
        ts_in = str(row.get("timestamp_in") or "").strip()
        if not ts_in:
            continue
        raw_rows.append(
            {
                # Preserve exact chip_id string including leading zeros
                "chip_id": str(row.get("chip_id") or "").strip(),
                "cat_name": str(row.get("cat_name") or "").strip() or "Unnamed",
                "station": str(row.get("station") or "litter_box").strip() or "litter_box",
                "timestamp_in": ts_in,
                "timestamp_out": str(row.get("timestamp_out") or ts_in).strip(),
                "duration_s": max(0, int(float(row.get("duration_s") or 0))),
                "source": str(row.get("source") or "local_csv").strip() or "local_csv",
            }
        )

    raw_rows.sort(key=lambda r: r["timestamp_in"])
    deduped: list[dict[str, Any]] = []
    last_seen: dict[str, float] = {}
    deduped_count = 0

    for r in raw_rows:
        key = f"{r['chip_id'] or r['cat_name']}::{r['station']}"
        ts = _parse_iso_ts(r["timestamp_in"])
        prev = last_seen.get(key)
        if ts is not None and prev is not None and abs(ts - prev) <= 10.0:
            deduped_count += 1
            continue
        if ts is not None:
            last_seen[key] = ts
        deduped.append(r)

    return {"rows": deduped, "deduped_count": deduped_count}


def summarize_cat_visits(
    cat_label: str,
    daily_counts: list[dict[str, Any]],
    *,
    station: str = "litter_box",
    is_simulated: bool = False,
) -> dict[str, Any]:
    ordered = sorted(
        [
            {"date": str(d["date"]), "count": max(0, int(d["count"]))}
            for d in daily_counts
            if d.get("date") is not None and d.get("count") is not None
        ],
        key=lambda x: x["date"],
    )
    days_observed = len(ordered)
    baseline_status = "mature" if days_observed >= 7 else "immature"

    if days_observed == 0:
        return {
            "cat_label": cat_label or "Unnamed",
            "station": station,
            "is_simulated": bool(is_simulated),
            "days_observed": 0,
            "baseline_status": "immature",
            "leave_one_out_mean": 0.0,
            "leave_one_out_std": 0.0,
            "latest_24h_count": 0,
            "alert_level": "normal",
            "legal_disclaimer": OFFICIAL_DISCLAIMER_ART35,
        }

    latest = ordered[-1]
    baseline = ordered[:-1] if days_observed > 1 else ordered
    mean_val = sum(d["count"] for d in baseline) / len(baseline)
    variance = sum((d["count"] - mean_val) ** 2 for d in baseline) / len(baseline)
    std_val = math.sqrt(variance)

    alert_level = "normal"
    if latest["count"] == 0:
        alert_level = "high"
    elif days_observed >= 2 and (
        (std_val > 0 and latest["count"] > mean_val + 2 * std_val)
        or (std_val == 0 and mean_val > 0 and latest["count"] >= mean_val + 3)
    ):
        alert_level = "medium"

    return {
        "cat_label": cat_label or "Unnamed",
        "station": station,
        "is_simulated": bool(is_simulated),
        "days_observed": days_observed,
        "baseline_status": baseline_status,
        "leave_one_out_mean": round(mean_val, 2),
        "leave_one_out_std": round(std_val, 2),
        "latest_24h_count": latest["count"],
        "alert_level": alert_level,
        "legal_disclaimer": OFFICIAL_DISCLAIMER_ART35,
    }
