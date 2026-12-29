#!/bin/sh
# Generate a throwaway legacy wallet key in regtest and sign + verify a message.
set -eu
mkdir -p /tmp/btc
bitcoind -regtest -datadir=/tmp/btc -daemonwait -fallbackfee=0.0001 -listen=0 >/dev/null
cleanup() { bitcoin-cli -regtest -datadir=/tmp/btc stop >/dev/null 2>&1 || true; }
trap cleanup EXIT
bitcoin-cli -regtest -datadir=/tmp/btc createwallet pqtest >/dev/null
ADDR=$(bitcoin-cli -regtest -datadir=/tmp/btc -rpcwallet=pqtest getnewaddress "" legacy)
INFO=$(bitcoin-cli -regtest -datadir=/tmp/btc -rpcwallet=pqtest getaddressinfo "$ADDR")
PUB=$(printf '%s\n' "$INFO" | sed -n 's/^[[:space:]]*"pubkey": "\([0-9a-f]*\)",\{0,1\}$/\1/p' | head -n 1)
SIG=$(bitcoin-cli -regtest -datadir=/tmp/btc -rpcwallet=pqtest signmessage "$ADDR" "pq index signature test")
VERIFIED=$(bitcoin-cli -regtest -datadir=/tmp/btc -rpcwallet=pqtest verifymessage "$ADDR" "$SIG" "pq index signature test")
printf '{"address":"%s","public_key_hex":"%s","signature_base64":"%s","message":"%s","verified":%s}\n' "$ADDR" "$PUB" "$SIG" "pq index signature test" "$VERIFIED"
