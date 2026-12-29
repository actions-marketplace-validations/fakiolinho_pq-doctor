#!/bin/sh
# Generate a throwaway keypair and sign an off-chain test message.
set -eu
rm -f /tmp/keypair.json
solana-keygen new --no-bip39-passphrase --force -o /tmp/keypair.json >/dev/null 2>&1
solana config set --keypair /tmp/keypair.json >/dev/null 2>&1
PUB=$(solana-keygen pubkey /tmp/keypair.json)
SIG=$(solana sign-offchain-message "pq index signature test" 2>/dev/null)
printf '{"public_key_base58":"%s","signature_base58":"%s","message":"%s"}\n' "$PUB" "$SIG" "pq index signature test"
