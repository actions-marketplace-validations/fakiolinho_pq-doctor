---
title: "Amazon Linux 2023, CentOS Stream 9 and Rocky Linux 9 leave ML-KEM off by default in the crypto policy"
featured: true
description: "They ship OpenSSL 3.5 with X25519MLKEM768, but their DEFAULT policy omits it; DEFAULT:PQ enables it."
published_at: "2026-12-26"
status: verified
products: [amazon-linux, centos-stream, rocky-linux]
cases:
  - amazon-linux/2023/server/default/test-image
  - centos-stream/9/server/default/test-image
  - rocky-linux/9/server/default/test-image
verification: "OpenSSL 3.6.1 s_client and s_server against each distribution's own OpenSSL"
---

**Claim:** Amazon Linux 2023, CentOS Stream 9 and Rocky Linux 9 ship an OpenSSL that supports the hybrid `X25519MLKEM768` group, but their default system crypto policy leaves it off by default.

## Intent

We did not find a vendor statement in the measured artifacts saying whether this default is intentional for the 9 line. CentOS Stream 10 and Rocky Linux 10 measured PQ ready by default on the same OpenSSL 3.5.10, which suggests the 9 line keeps ML-KEM opt-in. A related question about the EL9 default policy was filed in the upstream crypto-policies tracker: [redhat-crypto/fedora-crypto-policies#66](https://gitlab.com/redhat-crypto/fedora-crypto-policies/-/work_items/66). It is closed, with no public comment visible without signing in. This report describes the measured default, not a defect.

### Public answer for Amazon Linux 2023

A public question about Amazon Linux 2023 was answered in [amazonlinux/amazon-linux-2023#1169](https://github.com/amazonlinux/amazon-linux-2023/issues/1169). A reply said leaving ML-KEM off by default in AL2023 is intentional, linked the [AL2023 post-quantum crypto-policies documentation](https://docs.aws.amazon.com/linux/al2023/ug/crypto-policies-pq.html), and said Amazon Linux 2027 (Preview) enables PQ by default.

## What the index measured

| Distribution | Tested OpenSSL | Result | What pq-doctor reported |
|---|---|---|---|
| Amazon Linux 2023 | 3.5.8 | Not PQ ready | OpenSSL 3.5.8 supports X25519MLKEM768, but the crypto policy DEFAULT doesn't offer it |
| CentOS Stream 9 | 3.5.10 | Not PQ ready | OpenSSL 3.5.10 supports X25519MLKEM768, but the crypto policy DEFAULT doesn't offer it |
| Rocky Linux 9 | 3.5.10 | Not PQ ready | OpenSSL 3.5.10 supports X25519MLKEM768, but the crypto policy DEFAULT doesn't offer it |

These rows come from host scans of the pinned distribution images. The raw reports and exact
commands are linked under **Evidence** below.

## Independent verification

We reran the check with OpenSSL 3.6.1 `s_client`/`s_server`, independent of pq-doctor, against
each distribution's own OpenSSL build and policy files.

```text
# Amazon Linux 2023
OpenSSL 3.5.8 25 Aug 2026
POLICY: DEFAULT
Groups = *X25519:secp256r1:X448:secp521r1:secp384r1:ffdhe2048:ffdhe3072:ffdhe4096:ffdhe6144:ffdhe8192

# default handshake
Peer Temp Key: X25519, 253 bits
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384

# client offering only X25519MLKEM768
ssl/tls alert handshake failure (SSL alert number 40)
Cipher is (NONE)

# server started with explicit -groups X25519MLKEM768, client offering only X25519MLKEM768
Negotiated TLS1.3 group: X25519MLKEM768
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
```

```text
# Rocky Linux 9 (docker.io/rockylinux/rockylinux:9)
OpenSSL 3.5.9 29 Sep 2026
POLICY: DEFAULT
Groups = *X25519:secp256r1:X448:secp521r1:secp384r1:ffdhe2048:ffdhe3072:ffdhe4096:ffdhe6144:ffdhe8192

# default handshake
Peer Temp Key: X25519, 253 bits
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384

# client offering only X25519MLKEM768
ssl/tls alert handshake failure (SSL alert number 40)
Cipher is (NONE)

# server started under DEFAULT:PQ, client offering only X25519MLKEM768
Negotiated TLS1.3 group: X25519MLKEM768
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
```

```text
# Red Hat UBI 9 (registry.access.redhat.com/ubi9/ubi:latest)
Red Hat Enterprise Linux 9.9 (Plow)
POLICY: DEFAULT
Groups = *X25519:secp256r1:X448:secp521r1:secp384r1:ffdhe2048:ffdhe3072:ffdhe4096:ffdhe6144:ffdhe8192
default handshake: Peer Temp Key: X25519, 253 bits
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384

# client offering only X25519MLKEM768
ssl/tls alert handshake failure (SSL alert number 40)
Cipher is (NONE)
```

```text
# CentOS Stream 9
OpenSSL 3.5.10 1 Dec 2026
POLICY: DEFAULT
Groups = *X25519:secp256r1:X448:secp521r1:secp384r1:ffdhe2048:ffdhe3072:ffdhe4096:ffdhe6144:ffdhe8192

# default handshake
Peer Temp Key: X25519, 253 bits
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384

# client offering only X25519MLKEM768
ssl/tls alert handshake failure (SSL alert number 40)
Cipher is (NONE)

# server started with explicit -groups X25519MLKEM768
Negotiated TLS1.3 group: X25519MLKEM768
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
```

### Real EC2 instance: Amazon Linux 2023

We launched a temporary Amazon Linux 2023 instance from the latest AL2023 AMI
(`ami-03bb220679d2049ac`) and ruled out the container image as the cause:

```text
PRETTY_NAME="Amazon Linux 2023.12.20261219"
OpenSSL 3.5.8 25 Aug 2026 (Library: OpenSSL 3.5.8 25 Aug 2026)
POLICY=DEFAULT
Groups = *X25519:secp256r1:X448:secp521r1:secp384r1:ffdhe2048:ffdhe3072:ffdhe4096:ffdhe6144:ffdhe8192

# OpenSSL 3.6.1 client from outside the instance
default: Peer Temp Key: X25519, 253 bits / TLSv1.3 / TLS_AES_256_GCM_SHA384
only X25519MLKEM768: ssl/tls alert handshake failure (SSL alert number 40); Cipher is (NONE)
```

### Documented fix: enable the shipped PQ policy

The RHEL-family images include a `PQ` crypto-policy subpolicy
(`/usr/share/crypto-policies/policies/modules/PQ.pmod`). Applying it is enough; no OpenSSL
upgrade or explicit server option is needed.

```text
$ update-crypto-policies --set DEFAULT:PQ
Setting system policy to DEFAULT:PQ
$ update-crypto-policies --show
DEFAULT:PQ
$ grep -i '^Groups' /etc/crypto-policies/back-ends/opensslcnf.config
Groups = *?X25519MLKEM768:?x25519_mlkem768:?SecP256r1MLKEM768:?p256_mlkem768:?SecP384r1MLKEM1024:?p384_mlkem1024/*X25519:secp256r1:X448:secp521r1:secp384r1:ffdhe2048:ffdhe3072:ffdhe4096:ffdhe6144:ffdhe8192

# server started under DEFAULT:PQ, client offering only X25519MLKEM768
Negotiated TLS1.3 group: X25519MLKEM768
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
```

Verified with OpenSSL 3.6.1 against Amazon Linux 2023, CentOS Stream 9, Rocky Linux 9 and UBI 9.
On Amazon Linux 2023 the `update-crypto-policies` command is in the optional
`crypto-policies-scripts` package (`dnf install crypto-policies-scripts`); CentOS Stream 9,
Rocky Linux 9 and UBI 9 ship it.

## Why this matters

Upgrading the OpenSSL package is not enough on these images: the policy file removes ML-KEM from
the default group list. Programs that use the system policy get classical `X25519` unless the
policy or explicit group list is changed. The explicit-group handshake proves the shipped OpenSSL
binary supports the hybrid group, and `DEFAULT:PQ` is the documented, verified switch.

**Scope:** independent verification with OpenSSL 3.6.1 covered the pinned Amazon Linux 2023,
CentOS Stream 9, Rocky Linux 9 and Red Hat UBI 9 images. Other images or policy profiles were not
tested in this report.
