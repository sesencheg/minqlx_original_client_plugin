# Original Client Only

A minqlx plugin that detects and blocks ioquakezero clients on Quake Live servers.

## Installation

1. Copy `original_client.py` to your `minqlx-plugins` directory.
2. Add `original_client` to the existing `qlx_plugins` list in `server.cfg`.
3. Restart the server or run `!load original_client` as a minqlx admin.

## Configuration

Add to `server.cfg`:

```cfg
set qlx_originalClientOnly "1"
```

- `1` — block detected clients (default).
- `0` — log detected clients without blocking.

Detection relies on the `ioql` userinfo identifier and does not guarantee client authenticity.
