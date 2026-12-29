---
report: configuration-limits-kafka-gnutls-java21
subject: "Alpine gnutls 3.8.14 package is built without ML-KEM groups"
products: [gnutls]
status: prepared
---
Hello Alpine Linux package maintainers,

The Post-Quantum Index measured the gnutls 3.8.14 package on Alpine Linux 3.25 (the pinned alpine:3.25 image). The build's supported group list contains no ML-KEM groups, and the documented priority string '+X25519MLKEM768' is rejected with a syntax error, so the measured package cannot negotiate hybrid ML-KEM by configuration.

We verified the group list and priority-string behavior independently with gnutls-cli, and the raw pq-doctor report is linked from the report. A build with the ML-KEM provider (leancrypto) changes this result.

Report: https://postquantumindex.org/reports/configuration-limits-kafka-gnutls-java21/

If a newer package or a build with leancrypto changes this, please reply in the Alpine package tracker. This is a public measurement note, not a vulnerability report.

Marios Fakiolas
Post-Quantum Index
