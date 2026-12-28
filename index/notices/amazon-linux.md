---
report: default-crypto-policy-blocks-mlkem
subject: "Amazon Linux 2023 ships OpenSSL 3.5.8 with ML-KEM, but the DEFAULT crypto policy omits it"
products: [amazon-linux]
status: prepared
---
Hello,

The Post-Quantum Index measured Amazon Linux 2023 (amazonlinux:2023 and a current AL2023 EC2 instance). The shipped OpenSSL 3.5.8 supports X25519MLKEM768, but the DEFAULT system crypto policy removes the ML-KEM groups from the default group list, so a default TLS 1.3 handshake negotiates classical X25519 and a client offering only X25519MLKEM768 gets a handshake failure alert.

The shipped PQ policy module fixes it: install the optional crypto-policies-scripts package, run `update-crypto-policies --set DEFAULT:PQ`, and restart services. We verified the default and DEFAULT:PQ behavior with OpenSSL 3.6.1 against the pinned image and the EC2 instance.

Report and transcripts: https://postquantumindex.org/reports/default-crypto-policy-blocks-mlkem/

If this default is intentional or a future update changes it, please reply. This is a public measurement note, not a vulnerability report.

HelloWorld PC
Post-Quantum Index
