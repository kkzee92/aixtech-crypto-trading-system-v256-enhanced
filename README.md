# aixtech-crypto-trading-system-v256-enhanced

**v256 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, adaptive confluence scoring and dynamic weights (StochRSI, Supertrend proxy, VWAP, MACD histogram, Bollinger Band deviation, ADX trend strength, OBV volume proxy, Ichimoku cloud proxy, CCI proxy, Williams %R proxy, MFI proxy, Force Index proxy, CMF proxy, Aroon Oscillator proxy, RSI divergence proxy, volume profile proxy, Stochastic Momentum Index (SMI) proxy, **True Strength Index (TSI) proxy**, Cumulative Volume Delta (CVD) proxy), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns, context redaction, structured output validation, and immutable audit chaining from zeekiankok92 and prior versions.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v256

- **Adaptive multi-factor strategies**: Dynamic weighted confluence scoring (regime/ADX/Ichimoku/CCI/Williams%R/MFI/CMF/Aroon/RSI-div/volume-profile/SMI/TSI/CVD-aware), volatility-adjusted thresholds and size scaling, refined multi-horizon (EMA + Supertrend + ADX + Ichimoku + CCI + Williams%R + MFI + CMF + Aroon + RSI divergence proxy + SMI + TSI proxies), momentum (RSI/StochRSI/MACD/CCI/Williams%R/MFI/SMI/TSI), volume/OBV/Force Index/VWAP/BB/CMF/volume profile/CVD filters.
- **Improved asset-class specialization**: Distinct adaptive parameters for BTC (conservative, wider ATR + high ADX/Ichimoku/CCI/Williams%R/MFI/CMF/Aroon/RSI-div/SMI/TSI preference), ETH (funding + relative + TSI), Alts (liquidity-ranked momentum + OBV + MFI + CMF + volume profile + SMI + TSI + CVD), DeFi (higher controls + on-chain proxies + TSI).
- **Advanced anomaly & regime detection**: Pre-filters with dynamic thresholds; ADX + Ichimoku + CCI + Williams%R + MFI + CMF + Aroon + RSI divergence + SMI + TSI-based trend strength; regime-aware size scaling and weight adjustment; CVD divergence detection.
- **Strengthened zero-trust & data security**: Expanded redacted agent contexts only (additional patterns for seeds, private keys, API tokens, JWT, wallet addresses including Solana/ETH/BTC, exchange API signatures, mnemonic variants); no raw keys; deterministic risk gates with tighter ADX/CCI/Williams%R/MFI/CMF/Aroon/liquidity/RSI-div/SMI/TSI; HMAC-chained immutable audit logs with correlation IDs and expanded metadata; multi-layer kill switches; input validation; AI-agent harness isolation patterns from zeekiankok92; structured signal validation; expanded sensitive-key redaction; rate-limit and circuit-breaker stubs.
- **New utilities**: Enhanced context redactor (additional patterns including seed phrases, JWTs, multi-chain wallet addresses, exchange-specific keys), stronger audit chaining, TSI/SMI/RSI divergence/volume profile/CVD/CMF/Aroon/MFI/Force Index/Ichimoku/OBV/ADX/Williams%R integration stubs, DeFi strategy module, signal schema validation.
- **Builds on**: v255, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter + multi-source + CVD)
        ↓
Multi-Agent Analysis Layer (specialists — fully redacted snapshots only)
        ↓
Multi-Factor Strategy Modules (per asset class + adaptive indicators + dynamic weighted confluence)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + ADX + CCI + Williams%R + MFI + CMF + Aroon + RSI-div + SMI + TSI + confluence + liquidity + Ichimoku)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v256)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Adaptive multi-horizon trend + regime + ADX/Ichimoku/CCI/Williams%R/MFI/CMF/Aroon/RSI-div/SMI/TSI | EMA, StochRSI, MACD, ATR, VWAP, BB, Supertrend, ADX, OBV, Ichimoku, CCI, Williams%R, MFI, Force Index, CMF, Aroon, RSI div, Vol profile, SMI, TSI, CVD | Lower        |
| ETH                  | Trend + funding + relative strength    | EMA, RSI/StochRSI, MACD, Funding, ETH/BTC, ADX, Ichimoku, CCI, Williams%R, MFI, CMF, Aroon, RSI div, SMI, TSI | Medium       |
| Major Alts           | Momentum + relative strength ranking   | RSI, Volume/OBV, Correlation to BTC, ATR, BB, ADX, Ichimoku, CCI, Williams%R, MFI, CMF, Vol profile, SMI, TSI, CVD | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| ATR, Volume surge, Spread, Supertrend, ADX, Ichimoku, CCI, Williams%R, MFI, CMF, Vol profile, SMI, TSI | Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                   | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy, Volume/OBV, Regime, Supertrend, BB, ADX, Ichimoku, CCI, Williams%R, MFI, CMF, RSI div, SMI, TSI | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials; use redaction utilities
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation, redacted context, input validation, structured output (AI harness patterns from zeekiankok92)
- [ ] Encryption at rest for state; least-privilege access controls
- [ ] ADX/Ichimoku/CCI/Williams%R/MFI/CMF/Aroon/RSI-div/SMI/TSI/regime filters to avoid low-strength entries
- [ ] Rate-limit and circuit-breaker stubs on data feeds
- [ ] CVD divergence monitoring for volume anomalies

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
