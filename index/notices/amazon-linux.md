---
report: default-crypto-policy-blocks-mlkem
subject: "Question: is ML-KEM intentionally left off by default in Amazon Linux 2023?"
products: [amazon-linux]
status: prepared
---
Hello,

We measured Amazon Linux 2023 (amazonlinux:2023 and a current AL2023 EC2 instance). It ships OpenSSL 3.5.8, which supports X25519MLKEM768, but the DEFAULT system crypto policy leaves the ML-KEM groups out of the default group list. A default TLS 1.3 handshake negotiates classical X25519, and a client offering only X25519MLKEM768 gets a handshake failure alert.

The shipped PQ policy module enables X25519MLKEM768: install the optional crypto-policies-scripts package, run `update-crypto-policies --set DEFAULT:PQ`, and restart services. We verified the default and DEFAULT:PQ behavior with OpenSSL 3.6.1 against the pinned image and the EC2 instance.

Is leaving ML-KEM off by default intentional for Amazon Linux 2023, and is a change planned? We want to describe the default accurately in our index report, not file this as a defect.

Report and transcripts: https://postquantumindex.org/reports/default-crypto-policy-blocks-mlkem/

Thank you,
Marios Fakiolas
Post-Quantum Index
