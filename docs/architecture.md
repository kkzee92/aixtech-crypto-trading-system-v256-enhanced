# System Architecture (v256)

Layered paper-only information system:
1. Data ingestion with anomaly pre-filter, multi-source validation, and CVD tracking.
2. Multi-agent analysis on fully redacted snapshots (AI harness isolation).
3. Asset-class specific multi-factor strategies with adaptive confluence (incl. RSI divergence, volume profile, SMI, TSI, and CVD proxies).
4. Deterministic RiskGate (non-bypassable, with TSI and CVD checks).
5. Simulated execution.
6. Immutable HMAC-chained audit log with version metadata.

Builds on patterns from zeekiankok92 and prior v2xx series.
