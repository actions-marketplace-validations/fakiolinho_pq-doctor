---
report: default-crypto-policy-blocks-mlkem
subject: "Post-Quantum Index finding for Rocky Linux"
products: [rocky-linux]
status: prepared
---
Hello,

The Post-Quantum Index published a factual finding that names Rocky Linux in its report "Amazon Linux 2023, CentOS Stream 9, Rocky Linux 9 and MySQL 9.7 block ML-KEM in the default crypto policy": https://postquantumindex.org/reports/default-crypto-policy-blocks-mlkem/

Rocky Linux was measured as Not PQ ready in its default image because its OpenSSL build supports X25519MLKEM768 but the default system crypto policy does not offer it; the documented DEFAULT:PQ switch was verified independently.

The report links the tested artifact digest, exact command, raw pq-doctor report and independent verification transcript. This is a public measurement note, not a vulnerability report. If a newer release or documented setting changes this behavior, please reply in the public issue tracker or developer list and we will measure it.

HelloWorld PC
Post-Quantum Index
