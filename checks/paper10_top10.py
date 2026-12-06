"""Catch signal or account regressions when switching to the passed cohort."""
import importlib.util
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("paper10", ROOT / "research/paper10/run.py")
paper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(paper)


def step(component, closes, turnover=1000, held=False, unfinished=100_000):
    rows = [{"close": str(close), "quote_volume": "1000"} for close in closes]
    rows[-1]["quote_volume"] = str(turnover)
    rows.append({"close": str(unfinished), "quote_volume": "999999999"})
    return paper.signal_step(component, [r["close"] for r in rows], held, daily_rows=rows)


def main():
    channel = {"entry_lookback_days": 15, "exit_lookback_days": 30}
    volume = {
        "family": "daily-close-range-relative-quote-volume",
        "parameters": {**channel, "volume_lookback_days": 40, "minimum_volume_ratio": 1.1},
    }
    breakout = [100] * 79 + [110]
    assert not step(volume, breakout, turnover=1099)["long"]
    assert step(volume, breakout, turnover=1100)["long"], "volume threshold equality must qualify"
    assert step(volume, [100] * 80, turnover=0, held=True)["long"], "low volume alone cannot exit"

    btc = {
        "family": "daily-channel-volume-asymmetric-ema-confirmation",
        "parameters": {**volume["parameters"], "EMA_span_days": 15,
                       "EMA_entry_band_fraction": 0.01, "EMA_exit_band_fraction": 0.03},
    }
    assert step(btc, breakout, turnover=1100)["long"]
    assert not step(btc, [100] * 79 + [100.5], turnover=1100)["long"], "EMA must confirm the breakout"
    context = step(btc, [100] * 55 + [130] * 24 + [120], turnover=0, held=True)
    assert not context["long"] and context["EMA_exit"] and not context["channel_exit"]

    eth = {
        "family": "daily-channel-asymmetric-ema-confirmation",
        "parameters": {**channel, "EMA_span_days": 34,
                       "EMA_entry_band_fraction": 0.0075, "EMA_exit_band_fraction": 0.005},
    }
    small_breakout = [100] * 79 + [100.9]
    assert step(eth, small_breakout)["long"]
    assert step(eth, small_breakout) == step(eth, small_breakout, unfinished=1), "unfinished candle leaks"
    eth["parameters"]["EMA_entry_band_fraction"] = 0.01
    assert not step(eth, small_breakout)["long"], "the two asymmetric entry thresholds must stay distinct"

    base = ROOT / "research/paper10/top10"
    plan = paper.ensure_plan(base)
    state = paper.initial_state(plan, "2026-12-06T00:00:00Z")
    assert list(state["portfolios"]) == [f"N{rank:02}" for rank in range(1, 11)]
    for rank, account in enumerate(state["portfolios"].values(), 1):
        split = (900, 1100) if rank <= 2 else (1000, 1000)
        for scene in account["scenarios"].values():
            for asset, cash in zip(("BTC", "ETH"), split):
                sleeve = scene["sleeves"][asset]
                assert Decimal(sleeve["cash_usdt"]) == cash and Decimal(sleeve["units"]) == 0
    print("Passed cohort signals, closed-candle causality and independent cash initialization verified")


if __name__ == "__main__":
    main()
