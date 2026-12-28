---
title: "pq-doctor on the PQC TLS lab dataset: 131 correct, 0 wrong, 13 abstained"
description: "A reproducible self-check of the pq-doctor development build (e21b7eb, based on 0.62.1) against the public sixteen-endpoint PQC TLS key-exchange lab dataset, with every raw probe report and the official self-check output."
published_at: "2026-12-28"
status: self-check
products: []
cases: []
verification: "Dataset selfcheck_v2.py against v2.0.0 ground truth, with raw pq-doctor probe reports"
---

**Claim:** Against the public PQC TLS key-exchange lab dataset (v2.0.0, sixteen scored endpoints), the pq-doctor development build at commit `e21b7eb` (Cargo version 0.62.1) gave **131 correct and 0 wrong** answers across 144 accuracy cells, and abstained on 13 cells.

This run adds two probes to pq-doctor: a pure ML-KEM-768 handshake (TLS 1.3, `MLKEM768` only) and a separate TLS 1.2-only handshake. Both are now recorded in probe evidence as `mlkem768_key_exchange`/`mlkem768_refused` and `tls12_key_exchange`/`tls12_refused`. The previous run, before those probes, scored 88 correct, 0 wrong and 56 abstained.

The dataset is from *A Ground-Truth Lab Dataset for Testing How TLS Scanners Report ML-KEM Key Exchange* by Georgios Feretzakis and Alexandros Papaspyridis ([arXiv:2612.05462](https://arxiv.org/abs/2612.05462), dataset DOI [10.5281/zenodo.24372079](https://doi.org/10.5281/zenodo.24372079), code and data at [securagenai/pqc-tls-benchmark-dataset](https://github.com/securagenai/pqc-tls-benchmark-dataset)). The paper's primary experiment scored sslscan, testssl.sh, SSLyze and pqaudit on twelve v1 endpoints; this is a separate self-check using the public v2.0.0 reusable lab and the dataset's own `tools/selfcheck_v2.py`.

## Result

The lab ran locally from `ghcr.io/securagenai/pqc-tls-lab:2.0.0` (digest `sha256:c90cf3190a5333b3e8a2484ca9752b024ec1839f228e0b49026c310a8cae7d2a`). Each of the sixteen scored endpoints was probed with the development build in default mode and with `--profile cnsa2`; the answers file and all 32 raw probe reports are published with the evidence transcript.

| Policy | Correct | Wrong | Abstained |
|---|---:|---:|---:|
| strict | 131 | 0 | 13 |
| lenient | 131 | 0 | 13 |

| Question | Correct | Wrong | Abstained |
|---|---:|---:|---:|
| x25519mlkem768_supported | 16 | 0 | 0 |
| secp256r1mlkem768_supported | 16 | 0 | 0 |
| secp384r1mlkem1024_supported | 12 | 0 | 4 |
| mlkem768_supported | 15 | 0 | 1 |
| mlkem1024_supported | 15 | 0 | 1 |
| any_hybrid_supported | 12 | 0 | 4 |
| any_pq_pure_supported | 15 | 0 | 1 |
| tls12_handshake_succeeds | 15 | 0 | 1 |
| tls13_handshake_succeeds | 15 | 0 | 1 |

## How answers were mapped

The mapping was fixed from the probe fields before scoring, and unknowns were used rather than guessing:

- `x25519mlkem768_supported` and `secp256r1mlkem768_supported`: `yes` when pq-doctor's post-quantum-only handshake accepted that group; `no` when it accepted only the other offered hybrid or refused both.
- `secp384r1mlkem1024_supported`: `yes` when the CNSA 2.0 profile reported the server accepts only the hybrid SecP384r1MLKEM1024; `no` when it reported that group refused too; otherwise `unknown`.
- `mlkem768_supported`: `yes` when the pure MLKEM768 handshake completed with `MLKEM768`; `no` when it was refused or the server does not speak TLS 1.3; otherwise `unknown`.
- `mlkem1024_supported`: `yes` when the CNSA 2.0 profile accepted pure MLKEM1024; `no` when it reported pure MLKEM1024 refused; otherwise `unknown`.
- `any_hybrid_supported`: `yes` if any tested hybrid was accepted; `no` only when all three named hybrids were refused; otherwise `unknown`.
- `any_pq_pure_supported`: `yes` when pure MLKEM768 or pure MLKEM1024 was accepted; `no` when both were refused; otherwise `unknown`.
- `tls12_handshake_succeeds`: `yes` when the TLS 1.2-only handshake completed; `no` when it was refused or the server does not speak TLS 1.2; otherwise `unknown`.
- `tls13_handshake_succeeds`: `yes` when a TLS 1.3 handshake completed or the CNSA 2.0 profile accepted pure MLKEM1024; `no` when the server reported it does not speak TLS 1.3; otherwise `unknown`.

## Tests

The new probes are covered by local TLS test cases in the repository:

- `tls::tests::pure_mlkem768_and_tls12_are_probed` checks a server offering MLKEM768 and TLS 1.2 and asserts both new evidence fields.
- `tls::tests::tls13_only_server_refuses_tls12_probe` checks a TLS 1.3-only server and asserts the TLS 1.2 refusal.
- `profile::probe_records_pure_mlkem768_and_tls12` runs the CLI and validates the new evidence fields against the report schema.

## Limitations

- SecP384r1MLKEM1024 is still only tested as a fallback after pure ML-KEM-1024 is refused. It was not observed on endpoints that accepted pure ML-KEM-1024 or where every default handshake failed.
- KX-16 returns no completed default handshake in pq-doctor, so its evidence fields remain unknown and account for 7 of the 13 abstentions.
- This is the dataset's self-check, not part of the authors' scored results and not a certification. The dataset is v2.0.0 with sixteen scored endpoints; the paper's primary experiment used twelve v1 endpoints.
- The tool version is a local development build at commit `e21b7eb` based on Cargo version 0.62.1; it is not a tagged release.

## Evidence

- [Self-check evidence transcript](/data/evidence/pqc-tls-lab-selfcheck.json)
- [Official self-check summary](/data/evidence/pqc-tls-lab/selfcheck-v2/summary.md)
- [Official self-check report JSON](/data/evidence/pqc-tls-lab/selfcheck-v2/report.json)
- [Answers JSON](/data/evidence/pqc-tls-lab/answers-v2.json)
- [Raw pq-doctor probe reports](/data/evidence/pqc-tls-lab/raw/)
