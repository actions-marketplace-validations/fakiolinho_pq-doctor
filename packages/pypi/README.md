# postquantumindex-data (local source draft)

Compact verdict data for the [Post-Quantum Index](https://postquantumindex.org/developers/). This package source is not published to PyPI yet.

```sh
PYTHONPATH=packages/pypi python -c "from pq_index_data import get; print(get('python', '3.15'))"
```

CLI (from a checkout): `PYTHONPATH=packages/pypi python -m pq_index_data.cli python 3.15`. Schema: `postquantumindex.verdicts` version `1.0`. License: CC BY 4.0.
