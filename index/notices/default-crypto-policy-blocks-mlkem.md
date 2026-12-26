---
report: default-crypto-policy-blocks-mlkem
subject: "Amazon Linux 2023 and CentOS Stream 9 default crypto policy omits X25519MLKEM768"
products: [amazon-linux, centos-stream]
status: prepared
---
Hello,

The Post-Quantum Index measured the default TLS behavior of Amazon Linux 2023, CentOS Stream 9 and Red Hat UBI 9. All three ship an OpenSSL build that supports the hybrid `X25519MLKEM768` group, but their default system crypto policy (`DEFAULT`) does not offer it. As a result, TLS servers using the default policy negotiate classical `X25519` only and fail a client that offers only `X25519MLKEM768`.

The measured artifacts were:

- Amazon Linux 2023 (`docker.io/amazonlinux:2023`), OpenSSL 3.5.8
- CentOS Stream 9 (`quay.io/centos/centos:stream9`), OpenSSL 3.5.10
- Red Hat UBI 9 (`registry.access.redhat.com/ubi9/ubi:latest`), Red Hat Enterprise Linux 9.9

Independent verification with OpenSSL 3.6.1 `s_client` and `s_server` confirmed the default handshake selects `X25519`, refuses an `X25519MLKEM768`-only client, and negotiates `X25519MLKEM768` when the server is configured with the hybrid group. The shipped `PQ` crypto-policy module enables it with:

```sh
update-crypto-policies --set DEFAULT:PQ
```

Report and transcripts: https://postquantumindex.org/reports/default-crypto-policy-blocks-mlkem/

If a later update or the documented policy change addresses this, or if you would like us to test a specific image or configuration, please reply with the details and we will update the index.

HelloWorld PC
Post-Quantum Index
