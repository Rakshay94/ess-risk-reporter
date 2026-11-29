# ESS Risk Reporter — Enterprise Reporting & Risk Governance

- **Project ID:** `P29` (Wave 6 — Management / Analytics Consultant)
- **Mapped JDs:** JD-34 (KPMG ESS Associate Consultant)
- **Security Policy:** [SECURITY.md](./SECURITY.md)

## Executive Problem Statement
Enterprise risk reviews stall when control exceptions and stakeholder PII leak into unstandardized reports.

## Architecture
FastAPI + SQLite Control Rating + Pre-Report PII Redactor + React/TypeScript/Zod UI

## Quickstart
```bash
docker compose -f infra/docker-compose.yml up --build
```

## Measured `/evals` Benchmarks (`python -m pytest evals/ -v`)
| Metric | Measured Result |
|---|---|
| Golden Scenarios (`evals/golden_cases.json`) | `32 / 32` (`100.0%`) |
| Schema Adherence (Pydantic + Zod) | `100.0%` |
| Latency `p50` / `p95` | `10.3 ms` / `11.74 ms` |

## Interview Case-Study Talking Points
Automate SOX/ITGC exception ratings with zero PII leakage.
