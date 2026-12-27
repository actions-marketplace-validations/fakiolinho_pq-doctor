# Query the Post-Quantum Index

`pq-doctor index` downloads the compact public dataset and prints the measured verdict for a product
version, with its evidence page and signed receipt links.

```sh
pq-doctor index nginx 1.31
pq-doctor index python 3.14 --json
pq-doctor index postgresql 19 --source ./index.json
```

`--source` accepts the public URL (default `https://postquantumindex.org/data/v1/index.json`) or a
local copy of the v1 JSON. The query contacts only the index host and is listed in the contact line
like every other target. Use `--plan` to see the read or contact before it happens.

The data is also available as `/data/v1/index.json`. Package source drafts under `packages/npm` and
`packages/pypi` exist in the repository but are not published to npm or PyPI yet.
