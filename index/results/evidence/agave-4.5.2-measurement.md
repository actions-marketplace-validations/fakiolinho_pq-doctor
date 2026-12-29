# Agave 4.5.2 signing measurement (2026-12-29)

The retired Solana Labs CLI 1.18 row was replaced with the current Agave release from Anza.
Agave v4.5.2 was published on 2026-12-22 and is the latest stable release checked on 2026-12-29.

- Release: `https://github.com/anza-xyz/agave/releases/tag/v4.5.2`
- Release commit in `solana --version`: `cc3309b5`
- Official tarball: `https://github.com/anza-xyz/agave/releases/download/v4.5.2/solana-release-x86_64-unknown-linux-gnu.tar.bz2`
- Tarball SHA-256: `57705a1dc97306cdf5c43026c0b4baaa99c3b4601fc07c40dd42abc0f38a3933`
- Fixture: `index/harness/signing/agave/Dockerfile.4.5.2`
- Base image: `ubuntu:24.04@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09`
- Built fixture image ID: `sha256:7ebb5635e4ea2eb0fa17c065ed5308e2f86909471b093141ae072793c6cddb6f`
- Tool: pq-doctor 0.64.0 Linux x86_64 release binary, SHA-256 `c2989383b0067812ad1a50924e5f624aeed7a7c59b32b92d670cea91db007827` (verified against the release `SHA256SUMS`)
- Command: `pq-doctor blockchain --probe solana --json` inside the fixture with `--network none`
- Raw report: `index/results/raw/2026-12-29/solana-4.5-server-default-agave.json` (SHA-256 `2be8f281642e2f42e4d779c582825eacd99892f93ac9d1d478ee6a2eba680158`)
- Case key: `solana/4.5/server/default/agave`
- Result: test message signed with Ed25519 (classical); not PQ ready

The Agave release ships an x86_64 binary only, so the Dockerfile builds with
`--platform=linux/amd64`; the local measurement ran under Docker emulation on arm64 and used the
same pinned base digest and tarball hash.
