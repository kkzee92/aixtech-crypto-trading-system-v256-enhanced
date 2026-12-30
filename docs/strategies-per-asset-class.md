# Trading Strategies by Asset Class (v256 Enhanced)

Strategies consume normalized snapshots including multi-horizon indicators (EMA, Supertrend, ADX, Ichimoku, CCI, Williams %R, MFI, CMF, Aroon, RSI divergence proxy, volume profile proxy, SMI proxy, TSI proxy, CVD proxy), momentum (RSI, StochRSI, MACD, SMI, TSI), volume (OBV, Force Index, VWAP, BB, CVD), anomaly, and regime flags. They produce structured signals with adaptive confluence and volatility-aware size scaling.

## Bitcoin (BTC)

Conservative multi-horizon trend with high ADX/Ichimoku/CCI/Williams%R/MFI/CMF/Aroon/RSI-divergence/SMI/TSI preference, wider ATR-based risk, adaptive size reduction in non-trending regimes, and CVD confirmation.

## Ethereum (ETH)

Trend + funding rate + ETH/BTC relative strength, with CMF/Aroon/RSI-div/SMI/TSI confirmation.

## Major Altcoins

Momentum ranking with liquidity, volume, relative strength, CMF, volume profile, SMI, TSI, and CVD filters.

## Mid/Small Caps

High-volatility breakouts with strict liquidity, higher anomaly sensitivity, and TSI momentum filter.

## Stablecoins

Peg deviation and yield monitoring (informational).

## DeFi Tokens

Technical confluence + TVL/on-chain proxies; smaller size due to smart-contract risk, with CMF/RSI-div/SMI/TSI confirmation.

All signals must pass the deterministic RiskGate before any paper action.
