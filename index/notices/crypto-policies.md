---
report: default-crypto-policy-blocks-mlkem
subject: "Question: is ML-KEM intentionally left off by default in the EL9 crypto policy?"
products: [crypto-policies]
status: prepared
---
Hello crypto-policies maintainers,

We measured the default TLS crypto policy in fresh containers of CentOS Stream 9 (`quay.io/centos/centos:stream9`, digest `sha256:b33c02027732769fe042ef2c4b9ae7ba3f60bd9c04cc4bc0bae4ab99b25c9da9`, OpenSSL 3.5.10) and Rocky Linux 9 (`docker.io/rockylinux/rockylinux:9`, digest `sha256:bb5755f96bec05ff26165e779ec843d7167544be9e50770508f307019a6d05c4`, OpenSSL 3.5.9). Both OpenSSL builds list X25519MLKEM768, but the DEFAULT policy leaves the ML-KEM groups out of the default group list. A default TLS 1.3 handshake from a Debian 13 OpenSSL 3.5.10 client (`debian:13`, digest `sha256:db311a288aef4e4e0a3c2c1de9a948150774c7a16ac449fc117c899faff8902c`) negotiated classical X25519, and a client offering only X25519MLKEM768 received a handshake failure alert (TLS alert 40). A client offering both X25519MLKEM768 and X25519 negotiated X25519.

With OpenSSL 3.5.10 installed in the minimal image, CentOS Stream 10 (`quay.io/centos/centos:stream10`, digest `sha256:cd6f26541b81c79888f35ef10f0df31add383717774d84f3b73cec3d742f1a01`) and Rocky Linux 10 (`docker.io/rockylinux/rockylinux:10`, digest `sha256:d24beedc58f79b9e0e9289fedaa4fcbcbe692b1438883a86f177fd7c51053ca8`) negotiated X25519MLKEM768 by default. On the 9 line, `update-crypto-policies --set DEFAULT:PQ` added the hybrid groups to `opensslcnf.config` and both default and restricted clients negotiated X25519MLKEM768; reverting to `DEFAULT` returned X25519.

Is leaving ML-KEM off by default intentional for the 9 line, and is a change planned? We want to describe the measured default accurately in our index report, not file this as a defect.

Report and verification transcript: https://postquantumindex.org/reports/default-crypto-policy-blocks-mlkem/

Thank you,
Marios Fakiolas
Post-Quantum Index
