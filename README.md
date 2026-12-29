# KAT Paper Wallet

> **Status — 2026-12-29:** KAT testnet is live; check current height/peers at https://gateway.8ie8ieengine.xyz/api/status and explore at https://8ie8ieengine.xyz. Testnet KAT has no value. KAT mainnet is NOT live and remains NO-GO until independent review. CPU-only RandomX; AuxPoW inert; 12.375 KAT/block; 150-second target. Build functional technology that lasts.

- **2026-12-29 — KATRUNES / Katoshi terminology:** KAT fungible assets display as **KATRUNES** (singular **KatRune**), inscriptions as **Katordinals**, smallest unit **Katoshi** (1 KAT = 100,000,000 Katoshi), fees **Katoshi/vB** (BTC keeps sat), **Rare KATs** (`rare-sats` API aliases kept). Asset selector: KAT / KatRunes / Katordinals / KATLAS / characters / domains (.kat/.kom/.rom/.8ie), protected UTXOs, PSBT safety, TV watch-only. Display only — `/runes` canonical, `/katrunes` alias pending gateway deploy. Spec: [KATRUNES.md](https://github.com/RTBNXH/Killah-Audio-Tools/blob/main/KATRUNES.md). Testnet live, no value; **mainnet NO-GO** until independent review.



Single-file paper wallet generator for KAT (Killah Audio Tools), part of the RTBNXH ecosystem.

## Status

- **KAT testnet is live. KAT mainnet is NOT live** — the generator labels the mainnet option "not launched."
- Testnet coins have **no value**.
- This is pre-audit software. Do not use it to hold anything of real value.

## Use it offline

1. Download `kat-paper-wallet.html`.
2. Disconnect from the network.
3. Open the file locally in your browser (the page itself checks and shows Secure RNG / Offline / Local file status).
4. Generate, print, and store the paper somewhere safe and private.

Keys and seed phrases are generated locally in your browser with the Web Crypto secure RNG. The file makes no network calls and stores nothing.

## Warnings

- **Never share your seed phrase or private key with anyone.** Anyone who has them controls the wallet.
- Never type your seed phrase or private key into a website, chat, or app that asks for it.
- A printed paper wallet is a bearer instrument: whoever holds the paper can spend from it. Protect it like cash.
- Verify the address on the printed sheet before sending anything to it, and test with a small testnet amount first.

## Features

- Live at https://8ie8ieengine.xyz/paper-wallet.html. This repo file
  (sha256 `da59b77c…ddd`) carries the KAT-2026-047 hash-pinned CSP and
  is **not yet deployed** — it is no longer byte-identical to live
  until the pinned file is published and the live hash re-verified.
  Offline single file, CSP `connect-src 'none'` with every inline
  script/style block pinned by sha256 (no `'unsafe-inline'`;
  `tests/test_csp.py` re-verifies the pins), no
  storage/network/analytics, auto-clear, Back/Close with leave-confirm if
  generated-but-unprinted.
- Three print styles, same address/WIF/amount when switching, print
  selected style only: **A Secret Side** (red/black 4-panel fold/seal),
  **B Classic Orange** (bifold), **C Basic Fold-Half** (white one-page +
  numbered how-to).
- QR + print + import-verify (seed or WIF) before funding.
- Derivation: testnet coin type **1** (`m/86'/1'/0'/0/0`, same tkat1 as
  the web wallet); mainnet coin type **3001** — **mainnet NOT live**.
  WIF prefixes: testnet 241 / mainnet 203.

## License

AGPL-3.0 — see [LICENSE](LICENSE).

Built by DeWayn, Pioneer & Creator, RTBNXH. Next Hustle since 1997.
