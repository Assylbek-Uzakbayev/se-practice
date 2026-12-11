# Print Quote — JavaScript

Requires Node.js 24. There are no third-party dependencies. Start from the repository root.

```sh
cd sis-06/code
node server.mjs
```

Open http://127.0.0.1:4186. For JSON, request `GET /quote?quantity=3&finish=matte` with `Accept: application/json`. The default port is 4186. Both implementations listen only on loopback.

With both versions running, run `python sis-06/evidence/run_cases.py` from the repository root to compare them. Set no credentials. This prototype processes fictional price data, creates no orders, and persists no input.
