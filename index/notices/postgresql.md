---
report: postgresql-kafka-classical-defaults
subject: "PostgreSQL 19 defaults ssl_groups to classical X25519:prime256v1"
products: [postgresql]
status: prepared
---
Hello,

The Post-Quantum Index measured the official PostgreSQL 19 image (postgres:19-alpine). It defaults ssl_groups to X25519:prime256v1 and negotiates classical X25519. The documented setting ssl_groups=X25519MLKEM768 makes it ready after configuration; the measured PostgreSQL 15 to 17 images also negotiate classical secp256r1 even though their OpenSSL 3.5.10 supports ML-KEM.

We confirmed the default with an independent OpenSSL 3.6.1 s_client handshake and a separate configured case in the index.

Report: https://postquantumindex.org/reports/postgresql-kafka-classical-defaults/

If PostgreSQL's installer or another documented default should be measured, please reply in the public developer list. This is a public measurement note, not a vulnerability report.

Marios Fakiolas
Post-Quantum Index
