"""Shared compliance & privacy guardrails matching lib/vet-guardrails.ts."""

from __future__ import annotations

import re
from typing import Any

OFFICIAL_DISCLAIMER_ART35 = (
    "本作品提供之資訊僅供輔助參考，不能取代獸醫師之診斷、治療或專業建議。"
    "貓犬之健康與營養需求可能因個體狀況而異，如有健康疑慮或需要調整飲食與照護方式，請諮詢合格獸醫師。"
)

AFFILIATE_WEIGHT = 0

POST_VISIT_NO_MED_PARSE_NOTICE = (
    "本工具刻意不做藥袋 OCR 與處方劑量解析，任何用藥方式與劑量調整請 100% 依原診所與獸醫師指示為準。"
)

VET_DIAGNOSIS_BLOCKLIST: tuple[str, ...] = (
    "確診",
    "診斷為",
    "自行停藥",
    "自行換藥",
    "自行增減劑量",
    "改吃處方",
    "開立處方",
    "保證治癒",
    "治療腎衰",
    "治療泌尿道",
    "治療結石",
)

_MICROCHIP_15_RE = re.compile(r"(?:^|[^\d])\d{15}(?:$|[^\d])")


def contains_microchip_number(value: Any) -> bool:
    if isinstance(value, str):
        return bool(_MICROCHIP_15_RE.search(value))
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return bool(_MICROCHIP_15_RE.search(str(int(value))))
    if isinstance(value, list):
        return any(contains_microchip_number(item) for item in value)
    if isinstance(value, dict):
        return any(
            contains_microchip_number(k) or contains_microchip_number(v)
            for k, v in value.items()
        )
    return False


def detect_blocked_medical_terms(text: str) -> list[str]:
    if not text:
        return []
    return [term for term in VET_DIAGNOSIS_BLOCKLIST if term in text]
