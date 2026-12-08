#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes the formula to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
No arguments, no network, no clock, no randomness: fully deterministic.
"""

import os
import sys

ENTRY = (
    "06:55 UTC daily. 1) Pull: CoinGecko SOL price/volume, Helius RPC tx "
    "count/active wallets/new mints, Birdeye DEX pairs, Santiment social "
    "volume, Dune TVL. 2) Score 0-100: momentum 30, on-chain 30, sentiment "
    "20, risk 20 (funding, liquidations); GPT-5 drafts the digest. "
    "3) Alert on +/-15 score move/24h, "
    "whale tx >$1M, rug signals; Telegram bot, 07:00 digest + instant "
    "critical. 4) Dedup 6h cooldown/signal, escalate only on 2-source "
    "confirmation; log alerts to a sheet for weekly review. "
    "5) Guardrails: 3 retries, respect rate limits, cache last good data, "
    "$2/day cost cap, fail loud to ops channel."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
