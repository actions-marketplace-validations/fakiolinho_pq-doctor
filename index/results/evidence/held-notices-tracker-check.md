# Held notice tracker check (2026-12-29)

This check looked for existing public tracker items for the five notices still held in
`index/notices.yaml`. Reads were public and read-only. No notice was posted, and every notice
remains `prepared`.

| Product | Tracker and search | Finding | Decision |
|---|---|---|---|
| GnuTLS | GitLab `gnutls/gnutls` issues API, search terms `X25519MLKEM768`, `ML-KEM`, `post-quantum`, `leancrypto`, `Alpine` | Closest items are #1828 (closed, server group selection when FFDHE is also configured), #1713 (open, group selection behaviour), #1956 (open, public ML-KEM API) and #1649 (closed, liboqs build option). None reports the Alpine 3.8.14 package built without ML-KEM groups or the rejected `+X25519MLKEM768` priority string. | Keep prepared and held. |
| Java | OpenJDK Jira, searches for `X25519MLKEM768`, `ML-KEM`, `JEP 527` and Java 26 | JDK-8358541 and JDK-8369848 delivered JEP 527 for JDK 27; JDK-8387671 backported it to 25.0.5. No issue records the measured Java 26 build omitting `X25519MLKEM768`; JDK-8389911 is a closed duplicate about silent named-group handling. | Keep prepared and held. |
| Kafka | Apache Jira `KAFKA`, searches for `PQC`, `X25519MLKEM768`, `ML-KEM`, Java 25 and Docker | KAFKA-20728 is open for PQC TLS readiness, `SSLParameters.setNamedGroups()` and `ssl.named.groups`; comments record a drafted KIP-1376 and PR #22865. KAFKA-20857 is resolved and updated the Docker runtime base to Java 25 via PR #23063. | Existing tracker item covers the topic; keep prepared and do not duplicate while held. |
| PostgreSQL | PostgreSQL site search, git commit search and pgsql-hackers thread linked from `postgr.es` | The thread `[PATCH] Clarify that ssl_groups is for any key exchange groups` (Evan Si, 2026-06-01; Jacob Champion commits on 2026-12-04) notes that `ssl_groups` applies to post-quantum and hybrid key exchange. PostgreSQL 18 release notes say the default now includes X25519. No existing item was found proposing `X25519MLKEM768` as the default. | Keep prepared and held. |
| RabbitMQ | GitHub `rabbitmq/rabbitmq-server` issue search for `PQC`, `ML-KEM`, `X25519MLKEM768` and `quantum` | Issue #16748 is closed. Maintainer `michaelklishin` replied that RabbitMQ does not implement TLS, that Erlang 28 was not fully supported at that time, and later noted that Erlang's `ssl` application already lists `x25519mlkem768` when running Erlang 28.5.x with TLS compiled in. | Answered upstream; keep prepared and do not duplicate while held. |

Tracker URLs checked:

- `https://gitlab.com/gnutls/gnutls/-/issues`
- `https://bugs.openjdk.org/`
- `https://issues.apache.org/jira/projects/KAFKA`
- `https://www.postgresql.org/search/?q=ssl_groups&l=en`
- `https://github.com/rabbitmq/rabbitmq-server/issues/16748`
