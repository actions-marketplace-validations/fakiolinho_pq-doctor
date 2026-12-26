---
report: postgresql-kafka-classical-defaults
subject: "PostgreSQL 19 and Kafka 4.4 negotiate classical TLS groups by default"
products: [postgresql, kafka]
status: prepared
---
Hello,

The Post-Quantum Index measured the default TLS configuration of the official PostgreSQL 19 and Apache Kafka 4.4.0 images:

- PostgreSQL 19 (`postgres:19-alpine`, OpenSSL 3.5.10) defaults `ssl_groups` to `X25519:prime256v1` and negotiates `X25519`.
- Apache Kafka 4.4.0 (`apache/kafka:4.4.0`, SunJSSE / OpenJDK 25.0.4.1) negotiates `X25519` and rejects a client offering only `X25519MLKEM768`.

Independent OpenSSL 3.6.1 `s_client` handshakes against each service with the index test certificate confirmed both results. The PostgreSQL setting is documented and can be changed to `X25519MLKEM768`; we have a separate configured case showing that fix. We did not find a working server-side configuration for the bundled Kafka image in this measurement.

Report and transcripts: https://postquantumindex.org/reports/postgresql-kafka-classical-defaults/

If there is a documented Kafka or PostgreSQL setting we should measure, or a newer image that changes the default, please reply with the details and we will update the index.

HelloWorld PC
Post-Quantum Index
