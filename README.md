# The Daily Solana Research Formula

A practical AI workflow formula for automating daily Solana market research and alerting. `main.py` (Python stdlib only) writes the formula to `entry.txt`.

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/DigitalDreams-Px/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/DigitalDreams-Px/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

## The formula

SOLANA DAILY RESEARCH LOOP — 07:00 UTC cron. 1) PULL: CoinGecko SOL/USD+24h vol (10 req/min cap, 15m cache), Helius RPC on-chain (new mints, DEX vol, whale flows), LunarCrush sentiment, DefiLlama TVL, Birdeye trending. 2) SCORE: GPT-4o-mini ranks items 0-100; alert only if SOL ±5% 24h, DEX vol +50% vs 7d median, or whale tx >$1M. 3) ALERT: Telegram @SolDeskBot, dedupe 6h key, max 5/day, quiet 00:00-06:00 UTC unless ±10%. 4) LOG: SQLite + 07:30 digest. FAIL-SAFE: 3x retry 30s backoff; Helius down→Birdeye fallback; missing data→skip + PagerDuty page; $5/day LLM cap.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
