# Alpine GnuTLS notice verification (2026-12-29)

This record checks the remaining prepared notice in `index/notices/gnutls.md`: first an
existing-report search on Alpine's aports tracker, then a fresh-VM reproduction with
`gnutls-cli`, then a sentence map to transcript steps. The notice remains `prepared` and was
not sent.

## Alpine aports tracker search

Searches used the public GitLab API for `alpine/aports` issues on 2026-12-29:

- `mlkem`: 0 results
- `ml-kem`: 0 results
- `post-quantum`: 1 result, `update to gnupg 2.5` (unrelated)
- `quantum`: 12 results, unrelated older issues
- `leancrypto`: 0 results
- `X25519MLKEM768`: 0 results
- `gnutls leancrypto`: 0 results
- `gnutls ML-KEM`: 0 results
- `gnutls`: 100 results scanned; no report of the Alpine gnutls 3.8.14 package being built without ML-KEM groups.

No existing Alpine aports issue matching the finding was found.

## Fresh VM reproduction transcript

Step 1: Launch a fresh Ubuntu 24.04.5 LTS VM (`ami-0effa751368f23f99`, instance
`i-03151355bcf1bdf00`, public IPv4 `54.242.37.161`). The VM was temporary and terminated after the
check.

```text
$ . /etc/os-release && echo "$PRETTY_NAME" && uname -a
Ubuntu 24.04.5 LTS
Linux ip-172-31-27-224 7.0.0-1021-aws #22~24.04.1-Ubuntu SMP PREEMPT Wed Dec  2 14:32:18 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux
```

Step 2: Install Docker on the fresh VM.

```text
$ sudo apt-get update && sudo apt-get install -y docker.io
...
Processing triggers for man-db (2.12.0-4build2) ...
```

Step 3: Pull `alpine:3.25` and confirm the pinned digest matches
`index/harness/server-tls/gnutls/Dockerfile`.

```text
$ sudo docker pull alpine:3.25
...
Digest: sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e
Status: Downloaded newer image for alpine:3.25

$ sudo docker image inspect alpine:3.25 --format "{{index .RepoDigests 0}}"
alpine@sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e
```

Step 4: Install `gnutls` and `gnutls-utils` inside the pinned Alpine image and run the support
classification.

```text
$ sudo docker run --rm alpine:3.25 sh -c 'apk add --no-cache gnutls gnutls-utils >/dev/null 2>&1; echo GnuTLS=$(gnutls-cli --version | head -1); echo PACKAGE=$(apk info -v gnutls); gnutls-cli --list 2>&1 | grep "^Groups:"; gnutls-cli --priority "NORMAL:+X25519MLKEM768" --list 2>&1 | grep -m1 -E "Syntax error|Groups:"'
GnuTLS=gnutls-cli 3.8.14
PACKAGE=gnutls: TLS protocol implementation gnutls: https://www.gnutls.org/ gnutls: 2020 KiB
Groups: GROUP-SECP192R1, GROUP-SECP224R1, GROUP-SECP256R1, GROUP-SECP384R1, GROUP-SECP521R1, GROUP-X25519, GROUP-GC256B, GROUP-GC512A, GROUP-X448, GROUP-FFDHE2048, GROUP-FFDHE3072, GROUP-FFDHE4096, GROUP-FFDHE6144, GROUP-FFDHE8192
Syntax error at: +X25519MLKEM768
```

Step 5: Compare the observed output with the prepared notice sentence by sentence.

| Notice sentence | Transcript step | Match |
|---|---|---|
| The Post-Quantum Index measured the gnutls 3.8.14 package on Alpine Linux 3.25 (the pinned alpine:3.25 image). | Step 3 image digest `sha256:deacde...` matches the Dockerfile; Step 4 `GnuTLS=gnutls-cli 3.8.14` | Confirmed |
| The build's supported group list contains no ML-KEM groups | Step 4 `Groups:` line lists only classical/ECC/FFDHE groups and no ML-KEM group | Confirmed |
| the documented priority string `+X25519MLKEM768` is rejected with a syntax error | Step 4 `Syntax error at: +X25519MLKEM768` | Confirmed |
| so the measured package cannot negotiate hybrid ML-KEM by configuration | Step 4 group list and rejected priority string | Confirmed |
| We verified the group list and priority-string behavior independently with gnutls-cli | Step 4 fresh-VM `gnutls-cli` commands and output | Confirmed |
| the raw pq-doctor report is linked from the report | `index/reports/configuration-limits-kafka-gnutls-java21.md` and its published evidence link | Confirmed in the report |
| A build with ML-KEM support could change this result | Conditional statement; not a measurement claim | Kept as conditional |
| Report: https://postquantumindex.org/reports/configuration-limits-kafka-gnutls-java21/ | Link check returned HTTP 200 on 2026-12-29 | Confirmed |
| If a newer package or a build with leancrypto changes this, please reply in the Alpine package tracker. | Conditional request; not a measurement claim | Kept as conditional |
| Marios Fakiolas / Post-Quantum Index | Notice signature | Attribution only |

The fresh VM confirms the prepared Alpine packaging notice is ready to send after authorization.
