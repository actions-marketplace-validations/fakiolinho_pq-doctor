---
title: "pq-doctor on the PQC TLS lab dataset: 144 correct, 0 wrong, 0 abstained"
description: "A reproducible self-check of pq-doctor 0.64.0 against the public sixteen-endpoint PQC TLS key-exchange lab dataset using independent per-group handshakes, with every raw probe report and the official self-check output."
published_at: "2026-12-28"
status: self-check
products: []
cases: []
verification: "Dataset selfcheck_v2.py against v2.0.0 ground truth, with raw pq-doctor --enumerate-groups probe reports"
---

**Claim:** Against the public PQC TLS key-exchange lab dataset (v2.0.0, sixteen scored endpoints), pq-doctor 0.64.0 gave **144 correct and 0 wrong** answers across all 144 accuracy cells, with no abstentions.

Release 0.64.0 was rebuilt and checked on a fresh Ubuntu 24.04 VM on 2026-12-29. The dataset checkout was tag `v2.0.0` at commit `8c4238c7658fa6747f22ce30091e8d09c416dc22`. The probes ran from the published `ghcr.io/fakiolinho/pq-doctor:0.64.0` image (digest `sha256:0c39ae2774424d76fd5d03f75d4999fd5a907e44397650ae9d324194a0fc4aba`); `cargo install pq-doctor` on the same VM also installed 0.64.0. The dataset's `selfcheck_v2.py` reported 144 correct, 0 wrong and 0 abstained for both strict and lenient policies, with 144 of 144 accuracy rows supplied. The run is recorded in the [verification record](/data/evidence/default-crypto-policy-blocks-mlkem-verification.md) and [command transcript](/data/evidence/default-crypto-policy-blocks-mlkem-verification-transcript.md).

The probe now has an opt-in `--enumerate-groups` mode. It runs one independent TLS 1.3 handshake per named group (`X25519MLKEM768`, `SecP256r1MLKEM768`, `SecP384r1MLKEM1024`, `MLKEM768`, `MLKEM1024`) plus an independent TLS 1.2 handshake, without gating one probe on another. Each group result is recorded in `evidence.group_probes` as `accepted`, `refused` (a TLS alert) or `unknown` (timeout, reset or closed connection). Default scans stay light and do not enable enumeration.

The previous runs scored 88 correct, 0 wrong, 56 abstained, then 131 correct, 0 wrong, 13 abstained. The 13 abstentions came from chained probes: a failed default handshake stopped downstream probes (KX-16), and SecP384r1MLKEM1024 was only tried as a fallback after pure ML-KEM-1024 was refused.

The dataset is from *A Ground-Truth Lab Dataset for Testing How TLS Scanners Report ML-KEM Key Exchange* by Georgios Feretzakis and Alexandros Papaspyridis ([arXiv:2612.05462](https://arxiv.org/abs/2612.05462), dataset DOI [10.5281/zenodo.24372079](https://doi.org/10.5281/zenodo.24372079), code and data at [securagenai/pqc-tls-benchmark-dataset](https://github.com/securagenai/pqc-tls-benchmark-dataset)). The paper's primary experiment scored sslscan, testssl.sh, SSLyze and pqaudit on twelve v1 endpoints; this is a separate self-check using the public v2.0.0 reusable lab and the dataset's own `tools/selfcheck_v2.py`.

## Result

The lab ran locally from `ghcr.io/securagenai/pqc-tls-lab:2.0.0` (digest `sha256:c90cf3190a5333b3e8a2484ca9752b024ec1839f228e0b49026c310a8cae7d2a`). Each of the sixteen scored endpoints was probed with pq-doctor 0.64.0 in default mode and with `--profile cnsa2`, both with `--enumerate-groups`; the answers file and all 32 raw probe reports are published with the evidence transcript.

| Policy | Correct | Wrong | Abstained |
|---|---:|---:|---:|
| strict | 144 | 0 | 0 |
| lenient | 144 | 0 | 0 |

| Question | Correct | Wrong | Abstained |
|---|---:|---:|---:|
| x25519mlkem768_supported | 16 | 0 | 0 |
| secp256r1mlkem768_supported | 16 | 0 | 0 |
| secp384r1mlkem1024_supported | 16 | 0 | 0 |
| mlkem768_supported | 16 | 0 | 0 |
| mlkem1024_supported | 16 | 0 | 0 |
| any_hybrid_supported | 16 | 0 | 0 |
| any_pq_pure_supported | 16 | 0 | 0 |
| tls12_handshake_succeeds | 16 | 0 | 0 |
| tls13_handshake_succeeds | 16 | 0 | 0 |

## How answers were mapped

The mapping was fixed from `group_probes` and TLS 1.2 evidence before scoring the primary endpoints:

- Each named-group question is `yes` when that group's independent probe was `accepted`, `no` when it was `refused` (a TLS alert), and `unknown` when it was `unknown`.
- `any_hybrid_supported` is the OR of X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024; it is `no` only when all three were refused.
- `any_pq_pure_supported` is the OR of MLKEM768 and MLKEM1024; it is `no` only when both were refused.
- `tls12_handshake_succeeds` uses the independent TLS 1.2-only handshake.
- `tls13_handshake_succeeds` is `yes` when the mixed handshake used TLS 1.3 or any group probe was accepted; it is `no` when the mixed handshake used TLS 1.2 or the server does not speak TLS 1.3.
- Only a TLS alert counts as a refusal. Timeout, reset and closed connections stay `unknown` and never become a `no`.

## Tests

The enumeration mode is covered by local TLS test cases in the repository:

- `tls::tests::enumeration_probes_every_group_without_gating` checks a server that accepts only SecP384r1MLKEM1024 and asserts all five group results and the TLS 1.2 probe.
- `tls::tests::enumeration_classifies_only_alerts_as_refused` checks that closed or reset connections stay unknown while a TLS alert is refused.
- `profile::enumerate_groups_records_independent_group_probes` runs the CLI with `--enumerate-groups` and validates `group_probes` against the report schema.

## Limitations

- This is the dataset's self-check against the 144 accuracy cells, not part of the authors' scored results and not a certification.
- The 48 behaviour cells (browser-like outcome, classical forced by HelloRetryRequest, retry behaviour) are not answered yet and are outside this self-check; `--enumerate-groups` does not cover them.
- The tool was revised between the three runs against the same 16 endpoints; no held-out endpoints were available.
- The tool version is the tagged release 0.64.0, verified on 2026-12-29 on a fresh Ubuntu 24.04 VM; the answers file SHA-256 is `c693fd07fba5627278486c63d28a98a14eb47b4ca157c8bc251678ddc9338a6f`.
- The dataset is v2.0.0 with sixteen scored endpoints; the paper's primary experiment used twelve v1 endpoints.
- Endpoint history is still one day deep; no trend claims are made.

## Evidence

- [Self-check evidence transcript](/data/evidence/pqc-tls-lab-selfcheck.json)
- [Official self-check summary](/data/evidence/pqc-tls-lab/selfcheck-v2/summary.md)
- [Official self-check report JSON](/data/evidence/pqc-tls-lab/selfcheck-v2/report.json)
- [Answers JSON](/data/evidence/pqc-tls-lab/answers-v2.json)
- [Raw pq-doctor probe reports](/data/evidence/pqc-tls-lab/raw/)
