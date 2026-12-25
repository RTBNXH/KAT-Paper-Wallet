# KAT Paper Wallet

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

- Testnet / Mainnet (not launched) network selection
- Single key or seed sheet (12 / 24 words)
- Taproot (recommended), SegWit, or Legacy address types
- Spend + vault sheets, multiple wallets per print run
- Print ruler / zoom calibration for accurate paper sizing
- BIP38 note decryption

## License

AGPL-3.0 — see [LICENSE](LICENSE).

Built by DeWayn, Pioneer & Creator, RTBNXH. Next Hustle since 1997.
