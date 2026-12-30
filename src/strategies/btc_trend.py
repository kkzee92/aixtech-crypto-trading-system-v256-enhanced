"""BTC multi-horizon adaptive trend strategy (v256)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Conservative multi-factor trend following for Bitcoin."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        macd_hist = market_snapshot.get("macd_hist", 0)
        adx = market_snapshot.get("adx", 20)
        cci = market_snapshot.get("cci", 0)
        williams_r = market_snapshot.get("williams_r", -50)
        mfi = market_snapshot.get("mfi", 50)
        cmf = market_snapshot.get("cmf", 0)
        aroon_osc = market_snapshot.get("aroon_osc", 0)
        rsi_div = market_snapshot.get("rsi_divergence", 0)
        vol_poc = market_snapshot.get("volume_profile_poc", close)
        smi = market_snapshot.get("smi", 0)
        tsi = market_snapshot.get("tsi", 0)
        cvd = market_snapshot.get("cvd", 1.0)
        supertrend = market_snapshot.get("supertrend_bullish", False)
        ichimoku = market_snapshot.get("ichimoku_bullish", False)
        anomaly = market_snapshot.get("anomaly_score", 0)
        regime = market_snapshot.get("regime", "unknown")

        # Multi-horizon alignment with new proxies including SMI, TSI, CVD
        trend_aligned = ema20 > ema50 > ema200 and supertrend and ichimoku and cmf > 0 and aroon_osc > 20 and rsi_div >= 0 and smi > 0 and tsi > 0 and cvd > 1.0
        momentum_ok = 40 < rsi < 75 and 0.3 < stoch_rsi < 0.8 and macd_hist > 0 and 30 < mfi < 70 and smi > -20 and tsi > -15
        strength_ok = adx > 22 and -100 < cci < 150 and williams_r < -20
        near_poc = abs(close - vol_poc) / close < 0.015  # within 1.5% of volume POC

        confidence = 0.0
        action = "hold"
        size_hint = 0.0
        rationale = "No strong confluence."

        if trend_aligned and momentum_ok and strength_ok and anomaly < 0.2 and near_poc:
            action = "buy"
            base_conf = 0.5 + (adx - 20) / 100 + (cci / 200) + (mfi - 50) / 200 + (cmf * 0.5) + (aroon_osc / 200) + (rsi_div * 0.3) + (smi / 200) + (tsi / 150) + ((cvd - 1.0) * 0.4)
            # Adaptive weighting: reduce in high-vol or ranging regimes
            if regime == "ranging":
                base_conf *= 0.65
            elif regime == "volatile":
                base_conf *= 0.75
            confidence = min(0.92, base_conf)
            size_hint = 0.028 if regime == "trending" else 0.012  # adaptive size
            rationale = "Multi-horizon trend alignment with ADX/Ichimoku/CCI/Williams%R/MFI/CMF/Aroon/RSI-div/SMI/TSI/CVD/volume-POC confirmation."
        elif rsi > 80 or williams_r > -10 or mfi > 80 or cmf < -0.1 or rsi_div < -0.2 or smi < -40 or tsi < -30 or cvd < 0.9:
            action = "sell"
            confidence = 0.68
            size_hint = 0.018
            rationale = "Overbought conditions, negative CMF/CVD, bearish RSI divergence, or negative SMI/TSI detected."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {
                "trend_aligned": trend_aligned,
                "adx": adx,
                "cci": cci,
                "williams_r": williams_r,
                "mfi": mfi,
                "cmf": cmf,
                "aroon_osc": aroon_osc,
                "rsi_divergence": rsi_div,
                "smi": smi,
                "tsi": tsi,
                "cvd": cvd,
                "near_poc": near_poc,
                "regime": regime,
                "version": "v256",
            },
        }
