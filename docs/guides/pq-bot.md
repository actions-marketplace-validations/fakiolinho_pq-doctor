# PQ Doctor Bot

The **pq-doctor bot** is a GitHub Action that comments on pull requests with measured post-quantum verdicts and, when explicitly enabled, opens evidence-backed upgrade PRs.

It reads the same [Post-Quantum Index](https://postquantumindex.org/) data as the rest of the project. It does not use version numbers alone, does not auto-merge, and does not rewrite image digests.

## Comment mode

Add a workflow that runs on pull requests and grants `pull-requests: write`:

```yaml
name: PQ Doctor Bot

on:
  pull_request:
    paths:
      - "**/Dockerfile*"
      - "**/compose*.yml"
      - "**/compose*.yaml"
      - "**/package.json"
      - "**/package-lock.json"
      - "**/requirements*.txt"
      - "**/pyproject.toml"
      - "**/go.mod"
      - "**/Cargo.lock"
      - "**/composer.json"
      - "**/composer.lock"
      - "**/Gemfile"

permissions:
  contents: read
  pull-requests: write

jobs:
  pq-bot:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: fakiolinho/pq-doctor/pq-bot@main
        with:
          mode: comment
```

Pin the action to a release tag when one contains `pq-bot/`. Copyable workflow files are in `examples/workflows/pq-bot-comment.yml` and `examples/workflows/pq-bot-upgrade.yml`.

The workflow posts one sticky comment per pull request with:

- file and line
- artifact and version
- before and after verdicts
- key exchange
- index evidence and signed receipt links

A second run updates the same comment instead of adding another. Fork pull requests get a read-only token; the check still runs, and the bot skips writing the comment if GitHub refuses it.

## Upgrade mode

Upgrade mode runs on a schedule or manually from the default branch and opens one PR per product when the current line is measured **Not PQ ready** and a newer line is measured **PQ ready by default**.

```yaml
name: PQ Doctor Bot upgrades

on:
  schedule:
    - cron: "0 6 * * 1"
  workflow_dispatch:

permissions:
  contents: write
  pull-requests: write

jobs:
  pq-bot:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: fakiolinho/pq-doctor/pq-bot@main
        with:
          mode: upgrade
```

The bot updates Dockerfile and Compose image tags plus supported manifest constraints (`package.json`, `package-lock.json`, `requirements.txt`, `pyproject.toml`, `go.mod`, `composer.json`, `composer.lock` and `Gemfile` where the version constraint is safe to change). It skips digest-pinned lines, unmeasured versions, “PQ ready after configuration” lines, products with no measured ready line, and exact lockfile versions that need a registry patch lookup.

Each PR includes the before and after index evidence and the verification command. A rerun updates the same open PR for that product. It is never auto-merged.

## Configuration

Create `.github/pq.yml`:

```yaml
version: 1

comment:
  enabled: true
  fail-on: never        # never | not-ready | regression
  update-sticky: true

upgrade:
  enabled: true
  labels: [pq-upgrade]
  one-pr-per: product
  ignore: []
  paths:
    - Dockerfile
    - compose.yaml
    - requirements.txt
    - go.mod
    - Cargo.lock
```

- `comment.fail-on: never` reports only. `not-ready` fails when a changed artifact is measured Not PQ ready. `regression` fails when a change moves an artifact to a worse measured state.
- `upgrade.enabled` defaults to `true`; set it to `false` to disable upgrade PRs.
- `upgrade.paths` limits which files upgrade mode reads. When empty, tracked supported files are scanned.
- `upgrade.ignore` lists product ids to skip.
- `upgrade.max-prs` caps proposals per run; default 5.

## Run locally

The script uses only Python 3 and has a dry-run mode:

```bash
python3 pq-bot/pq_bot.py \
  --mode comment \
  --repo-dir . \
  --config examples/pq-bot.yml \
  --index-source https://postquantumindex.org/data/v1/index.json \
  --base-ref origin/main \
  --head-ref HEAD \
  --dry-run
```

For upgrade planning:

```bash
python3 pq-bot/pq_bot.py \
  --mode upgrade \
  --repo-dir . \
  --config .github/pq.yml \
  --index-source https://postquantumindex.org/data/v1/index.json \
  --dry-run
```

## Safety and limits

- Comment mode is read-only apart from one PR comment.
- Upgrade mode opens pull requests; it never pushes to the default branch and never merges.
- Only measured verdicts are used. Unmeasured versions are reported as “Not in index”.
- Third-party image rebuilds such as `bitnami/nginx` are not matched to official measured images.
- Digest-pinned images are skipped by upgrade mode until digest resolution is implemented.
- Exact lockfile versions that require a registry patch lookup (for example `Cargo.lock`) are reported in comments but skipped for automatic PRs.
