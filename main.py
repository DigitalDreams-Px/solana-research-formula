"""Daily Solana Research Formula — writes the formula to entry.txt.

Python stdlib only. Output dir comes from MAKEFUN_OUTPUT_DIR (default /output).
"""

# Output file: entry.txt (in MAKEFUN_OUTPUT_DIR, default /output).
# Deterministic: fixed formula string — no timestamps, randomness, or network calls.

import os

FORMULA = (
    "SOLANA DAILY RESEARCH LOOP \u2014 07:00 UTC cron. 1) PULL: CoinGecko SOL/USD+24h vol "
    "(10 req/min cap, 15m cache), Helius RPC on-chain (new mints, DEX vol, whale flows), "
    "LunarCrush sentiment, DefiLlama TVL, Birdeye trending. 2) SCORE: GPT-4o-mini ranks "
    "items 0-100; alert only if SOL \u00b15% 24h, DEX vol +50% vs 7d median, or whale tx >$1M. "
    "3) ALERT: Telegram @SolDeskBot, dedupe 6h key, max 5/day, quiet 00:00-06:00 UTC unless "
    "\u00b110%. 4) LOG: SQLite + 07:30 digest. FAIL-SAFE: 3x retry 30s backoff; Helius "
    "down\u2192Birdeye fallback; missing data\u2192skip + PagerDuty page; $5/day LLM cap."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600 gate"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
