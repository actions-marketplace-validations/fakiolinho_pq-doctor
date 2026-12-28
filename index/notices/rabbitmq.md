---
report: kafka-rabbitmq-fatal-alerts
subject: "RabbitMQ 4.3 negotiates classical X25519 and rejects a hybrid-only client"
products: [rabbitmq]
status: prepared
---
Hello,

The Post-Quantum Index measured the official RabbitMQ 4.3 image (rabbitmq:4.3) on Ubuntu 24.04 with OpenSSL 3.5.10. Its default TLS 1.3 handshake completes with classical X25519, while a client offering only X25519MLKEM768 receives a fatal insufficient-security alert. RabbitMQ 4.4 negotiates X25519MLKEM768 by default in the index.

We reproduced both handshakes independently with OpenSSL 3.6.1 s_client against the pinned image digest.

Report and rerunnable script: https://postquantumindex.org/reports/kafka-rabbitmq-fatal-alerts/

If a setting or newer release changes this behavior, please reply in the public issue tracker. This is a public measurement note, not a vulnerability report.

Marios Fakiolas
Post-Quantum Index
