---
report: configuration-limits-kafka-gnutls-java21
subject: "Post-Quantum Index finding for GnuTLS"
products: [gnutls]
status: prepared
---
Hello,

The Post-Quantum Index published a factual finding that names GnuTLS in its report "Kafka 4.4, GnuTLS on Alpine and Java 21 cannot enable ML-KEM by configuration": https://postquantumindex.org/reports/configuration-limits-kafka-gnutls-java21/

GnuTLS was measured as Not PQ ready because the measured build does not contain a hybrid ML-KEM group and the tested configuration could not enable one.

The report links the tested artifact digest, exact command, raw pq-doctor report and independent verification transcript. This is a public measurement note, not a vulnerability report. If a newer release or documented setting changes this behavior, please reply in the public issue tracker or developer list and we will measure it.

HelloWorld PC
Post-Quantum Index
