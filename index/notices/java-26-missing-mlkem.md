---
report: java-26-missing-mlkem
subject: "Java 26 supported groups omit X25519MLKEM768"
products: [java]
status: prepared
---
Hello,

The Post-Quantum Index measured the official Eclipse Temurin JDK images for Java 25 LTS, Java 26 and Java 27. Java 25 LTS (25.0.5.1) and Java 27 (27.0.1.1) negotiate `X25519MLKEM768` by default, while Java 26 (26.0.2.1) does not list `X25519MLKEM768` in its supported named groups and negotiates classical `secp384r1`.

We verified this independently with the JDK `SSLContext` supported-groups API and with direct OpenSSL 3.6.1 `s_server` handshakes restricted to a single group. Forcing `-Djdk.tls.namedGroups=X25519MLKEM768` on Java 26 fails at SSLContext initialisation with `IllegalArgumentException: ... contains no supported named groups`.

Report and transcripts: https://postquantumindex.org/reports/java-26-missing-mlkem/

If a later Java 26 patch restores the group, or if you want us to test a specific vendor build or update build, please reply and we will update the index.

HelloWorld PC
Post-Quantum Index
