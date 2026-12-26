---
report: stale-runtime-images-without-mlkem
subject: "Older runtime images ship stale OpenSSL bases without ML-KEM"
products: [python, node, php, ruby]
status: prepared
---
Hello,

The Post-Quantum Index measured the default HTTPS clients in four pinned runtime images:

- `python:3.8-slim` (Python 3.8.20, OpenSSL 3.0.14 on Debian 12)
- `node:23-alpine` (Node 23.11.1, OpenSSL 3.0.16 on Alpine 3.22)
- `php:8.0-cli` (PHP 8.0.30, OpenSSL 1.1.1w on Debian 11)
- `ruby:3.1` (Ruby 3.1.7, OpenSSL 3.0.15 on Debian 12)

Each client works against a classical-only OpenSSL 3.6.1 server and fails against a server restricted to `X25519MLKEM768`. The measured images were built before their bases gained ML-KEM support, so the runtime version line needs newer rebuilt images or a newer runtime line. Full metadata and handshake transcripts are in the report.

Report and transcripts: https://postquantumindex.org/reports/stale-runtime-images-without-mlkem/

If newer rebuilds of these lines have changed the result, please reply with the image references and we will measure them and update the index.

HelloWorld PC
Post-Quantum Index
