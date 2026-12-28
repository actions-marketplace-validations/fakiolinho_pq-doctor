---
report: java-26-missing-mlkem
subject: "Java 26 supported groups omit X25519MLKEM768; Java 25 LTS includes it from 25.0.5.1"
products: [java]
status: prepared
---
Hello,

The Post-Quantum Index measured the official Eclipse Temurin JDK images. Java 25 LTS 25.0.5.1 and Java 27 27.0.1.1 negotiate X25519MLKEM768 by default. Java 26 26.0.2.1 does not list X25519MLKEM768 in its supported named groups and negotiates classical secp384r1. The fix landed in a patch release of Java 25: the measured 25.0.5.1 image has it; Kafka's bundled OpenJDK 25.0.4.1 does not.

We verified this with the JDK SSLContext supported-groups API and direct OpenSSL 3.6.1 s_server handshakes, and the index records the Java 25 patch version named in the artifact table.

Report and transcripts: https://postquantumindex.org/reports/java-26-missing-mlkem/

If a later Java 26 patch or a specific vendor build changes this, please reply in the public issue tracker and we will measure it. This is a public measurement note, not a vulnerability report.

Marios Fakiolas
Post-Quantum Index
