"""Zero-dependency live verification script for Meow Test Lab public REST APIs & 7-tool Remote MCP."""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request


def fetch_json(url: str, method: str = "GET", payload: dict | None = None) -> tuple[int, dict]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "MeowTestLab-Verifier/1.0 (+https://meowtestlab.com)",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def main() -> int:
    base = (sys.argv[1] if len(sys.argv) > 1 else "https://meowtestlab.com").rstrip("/")

    # 1. MCP tools/list -> 7 read-only tools
    code, mcp = fetch_json(
        f"{base}/api/mcp",
        method="POST",
        payload={"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}},
    )
    assert code == 200, f"MCP HTTP {code}"
    tools = [t["name"] for t in mcp["result"]["tools"]]
    assert len(tools) == 7, f"Expected 7 tools, got {len(tools)}: {tools}"
    print(f"[PASS] MCP tools/list -> {len(tools)} tools")

    # 2. POST /api/v1/recommend
    code, rec = fetch_json(
        f"{base}/api/v1/recommend",
        method="POST",
        payload={"cat": {"age_band": "senior_7_10", "pickiness": "high"}, "top_k": 3},
    )
    assert code == 200 and rec["meta"]["commission_weight"] == 0
    print("[PASS] POST /api/v1/recommend -> commission_weight=0")

    # 3. GET /api/v1/calc/adopt-budget
    code, adopt = fetch_json(
        f"{base}/api/v1/calc/adopt-budget?cats=1&diet=mixed&litter=tofu&monthly_budget=5000&window_mesh=true&household_consent=true&microchip_ok=true",
    )
    assert code == 200 and adopt["readiness"]["level"] == "green"
    print("[PASS] GET /api/v1/calc/adopt-budget -> green")

    # 4. POST /api/v1/visits/summarize rejects 15-digit chip
    code, chip_err = fetch_json(
        f"{base}/api/v1/visits/summarize",
        method="POST",
        payload={"cat_label": "090012345678901", "daily_counts": [{"date": "2026-12-12", "count": 3}]},
    )
    assert code == 400 and chip_err.get("error") == "MICROCHIP_NOT_ALLOWED"
    print("[PASS] POST /api/v1/visits/summarize -> rejects 15-digit chip with 400")

    # 5. SVG Badge
    req = urllib.request.Request(
        f"{base}/api/v1/badge/farmina-nd.svg",
        headers={"User-Agent": "MeowTestLab-Verifier/1.0 (+https://meowtestlab.com)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        svg_text = resp.read().decode("utf-8")
        assert resp.status == 200 and "<svg" in svg_text
        print("[PASS] GET /api/v1/badge/farmina-nd.svg -> valid SVG")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
