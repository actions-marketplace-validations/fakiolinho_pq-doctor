---
report: second-base-openssl35
subject: "Post-Quantum Index finding for MariaDB"
products: [mariadb]
status: prepared
---
Hello,

The Post-Quantum Index published a factual finding that names MariaDB in its report "Base image decides for .NET 10 and MongoDB 8.3; MariaDB 12.3 on UBI 10 offers hybrid but prefers classical": https://postquantumindex.org/reports/second-base-openssl35/

MariaDB 12.3 on Ubuntu 24.04 with OpenSSL 3.0 does not offer ML-KEM; on UBI 10 with OpenSSL 3.5.10 it accepts secp256r1MLKEM768 but prefers classical secp256r1 when both are offered. The report records whether the base or the product decides.

The report links the tested artifacts, exact commands, raw pq-doctor reports and artifact metadata. This is a public measurement note, not a vulnerability report. If a newer release or documented setting changes this behavior, please reply in the public issue tracker or developer list and we will measure it.

HelloWorld PC
Post-Quantum Index
