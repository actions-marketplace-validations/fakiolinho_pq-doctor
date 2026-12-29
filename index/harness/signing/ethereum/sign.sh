#!/bin/sh
# Generate a throwaway ethkey keyfile and sign + verify a message.
set -eu
printf 'pq-index-test-pass' > /tmp/pass
ethkey generate --passwordfile /tmp/pass --lightkdf --json /tmp/key.json >/dev/null
INSPECT=$(ethkey inspect --passwordfile /tmp/pass --json /tmp/key.json)
SIGN=$(ethkey signmessage --passwordfile /tmp/pass --json /tmp/key.json "pq index signature test")
PUB=$(printf '%s\n' "$INSPECT" | sed -n 's/^[[:space:]]*"PublicKey": "\([0-9a-f]*\)",\{0,1\}$/\1/p' | head -n 1)
ADDR=$(printf '%s\n' "$INSPECT" | sed -n 's/^[[:space:]]*"Address": "\([^"]*\)",\{0,1\}$/\1/p' | head -n 1)
SIG=$(printf '%s\n' "$SIGN" | sed -n 's/^[[:space:]]*"Signature": "\([0-9a-f]*\)",\{0,1\}$/\1/p' | head -n 1)
if ethkey verifymessage --json "$ADDR" "$SIG" "pq index signature test" | tr -d '[:space:]' | grep -q '"Success":true'; then
  VERIFIED=true
else
  VERIFIED=false
fi
printf '{"address":"%s","public_key_hex":"%s","signature_hex":"%s","message":"%s","verified":%s}\n' "$ADDR" "$PUB" "$SIG" "pq index signature test" "$VERIFIED"
