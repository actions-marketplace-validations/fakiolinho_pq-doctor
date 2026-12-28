---
report: configuration-limits-kafka-gnutls-java21
subject: "Kafka 4.4.0 bundles OpenJDK 25.0.4.1 without X25519MLKEM768"
products: [kafka]
status: prepared
---
Hello,

The Post-Quantum Index measured the official Apache Kafka 4.4.0 image (apache/kafka:4.4.0). It bundles OpenJDK 25.0.4.1, whose supported named groups do not include X25519MLKEM768, so the broker negotiates classical X25519 and a client offering only X25519MLKEM768 receives a fatal unexpected-message alert. Java 25 LTS includes X25519MLKEM768 from patch 25.0.5.1, so a newer bundled JDK is the likely fix.

We verified this with the JDK supported-groups API and an independent OpenSSL 3.6.1 s_client handshake against the pinned image.

Reports: https://postquantumindex.org/reports/configuration-limits-kafka-gnutls-java21/ and https://postquantumindex.org/reports/kafka-rabbitmq-fatal-alerts/

If a newer Kafka image bundles a JDK with the group or documents a setting we should measure, please reply in the public issue tracker. This is a public measurement note, not a vulnerability report.

Marios Fakiolas
Post-Quantum Index
