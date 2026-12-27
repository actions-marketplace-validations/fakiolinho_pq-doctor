---
report: kafka-rabbitmq-fatal-alerts
subject: "Post-Quantum Index finding for RabbitMQ"
products: [rabbitmq]
status: prepared
---
Hello,

The Post-Quantum Index published a factual finding that names RabbitMQ in its report "Kafka 4.4 and RabbitMQ 4.3 fatal alerts come from hybrid-only probes, not failed defaults": https://postquantumindex.org/reports/kafka-rabbitmq-fatal-alerts/

RabbitMQ was measured as Not PQ ready. Independent OpenSSL s_client handshakes confirmed that the default TLS 1.3 handshake uses classical X25519 and that the fatal alert comes from a probe restricted to X25519MLKEM768 only.

The report links the tested artifact digest, exact command, raw pq-doctor report and independent verification transcript. This is a public measurement note, not a vulnerability report. If a newer release or documented setting changes this behavior, please reply in the public issue tracker or developer list and we will measure it.

HelloWorld PC
Post-Quantum Index
