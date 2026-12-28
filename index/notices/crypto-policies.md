---
report: default-crypto-policy-blocks-mlkem
subject: "Question: is ML-KEM intentionally left off by default in the EL9 crypto policy?"
products: [crypto-policies]
status: prepared
---
Hello crypto-policies maintainers,

We measured the default crypto policy in CentOS Stream 9 and Rocky Linux 9 images. Both ship OpenSSL 3.5.10, which supports X25519MLKEM768, but the DEFAULT policy leaves the ML-KEM groups out of the default group list. A default TLS 1.3 handshake negotiates classical X25519, and a client offering only X25519MLKEM768 gets a handshake failure alert.

CentOS Stream 10 and Rocky Linux 10 measured PQ ready by default on the same OpenSSL 3.5.10, and `update-crypto-policies --set DEFAULT:PQ` enables X25519MLKEM768 on the 9 line.

Is leaving ML-KEM off by default intentional for the 9 line, and is a change planned? We want to describe the default accurately in our index report, not file this as a defect.

Report and transcripts: https://postquantumindex.org/reports/default-crypto-policy-blocks-mlkem/

Thank you,
Marios Fakiolas
Post-Quantum Index
