---
report: configuration-limits-kafka-gnutls-java21
subject: "GnuTLS 3.8.14 on Alpine is built without ML-KEM groups"
products: [gnutls]
status: prepared
---
Hello,

The Post-Quantum Index measured the Alpine gnutls package 3.8.14. The build's supported group list contains no ML-KEM groups, and the documented priority string '+X25519MLKEM768' is rejected with a syntax error, so the measured build cannot negotiate hybrid ML-KEM by configuration.

We verified the group list and priority-string behavior independently with gnutls-cli, and the raw pq-doctor report is linked from the report.

Report: https://postquantumindex.org/reports/configuration-limits-kafka-gnutls-java21/

If a newer package or a build with leancrypto changes this, please reply in the public issue tracker. This is a public measurement note, not a vulnerability report.

Marios Fakiolas
Post-Quantum Index
