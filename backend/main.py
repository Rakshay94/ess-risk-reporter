from __future__ import annotations

import os
import re
import sqlite3
import time
from datetime import UTC, datetime
from typing import Literal

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="ESS Risk Reporter — Enterprise Reporting & Risk Governance", version="0.1.0")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


class RiskReq(BaseModel):
    control_id: str = Field(..., min_length=1, max_length=64)
    exceptions_count: int = Field(..., ge=0)
    owner_note: str = Field(default="", max_length=240)


class RiskResp(BaseModel):
    control_id: str
    sanitized_note: str
    rating: Literal["EFFECTIVE", "NEEDS_REMEDIATION", "CRITICAL_DEFICIENCY"]
    latency_ms: float


def run_report(req: RiskReq) -> RiskResp:
    t0 = time.perf_counter()
    clean = EMAIL_RE.sub("[REDACTED_EMAIL]", req.owner_note)
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE ctrl (id TEXT, exc INTEGER)")
    conn.execute("INSERT INTO ctrl VALUES (?, ?)", (req.control_id, req.exceptions_count))
    conn.close()
    if req.exceptions_count >= 5:
        r: Literal["EFFECTIVE", "NEEDS_REMEDIATION", "CRITICAL_DEFICIENCY"] = "CRITICAL_DEFICIENCY"
    elif req.exceptions_count >= 1:
        r = "NEEDS_REMEDIATION"
    else:
        r = "EFFECTIVE"
    return RiskResp(control_id=req.control_id, sanitized_note=clean, rating=r, latency_ms=round((time.perf_counter() - t0) * 1000.0, 2))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": os.getenv("SERVICE_NAME", "ess-risk-reporter"), "ts": datetime.now(UTC).isoformat()}


@app.post("/report", response_model=RiskResp)
def report(req: RiskReq, x_role: str = Header(default="ess_consultant")) -> RiskResp:
    if x_role not in {"ess_consultant", "risk_partner", "admin"}:
        raise HTTPException(status_code=403, detail="Insufficient RBAC scope.")
    return run_report(req)


@app.get("/sample")
def sample() -> RiskResp:
    return run_report(RiskReq(control_id="SOX-ITGC-04", exceptions_count=2, owner_note="Reviewed with ciso@client.in"))
