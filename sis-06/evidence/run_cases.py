"""Run the prewritten cases against the two local SIS 06 services."""

import argparse
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

CASES = Path(__file__).with_name("cases.json")
PORTS = {"code": 4186, "lowcode": 4187}


def read_quote(port, query):
    request = Request(
        f"http://127.0.0.1:{port}/quote?{query}",
        headers={"Accept": "application/json"},
    )
    try:
        response = urlopen(request, timeout=5)
    except HTTPError as error:
        response = error
    with response:
        result = json.load(response)
        status = response.status
        if "status" in result and result["status"] != status:
            raise ValueError(f"HTTP/body status mismatch: {status} / {result}")
        return {"status": status, **result}, response.headers


def run(implementation):
    port = PORTS[implementation]
    ok = True
    for case in json.loads(CASES.read_text()):
        results = [read_quote(port, case["query"])[0] for _ in range(case.get("repeat", 1))]
        passed = all(observed == case["expected"] for observed in results)
        print(json.dumps({"implementation": implementation, "id": case["id"],
                          "observed": results[0] if len(results) == 1 else results,
                          "verdict": "PASS" if passed else "FAIL"}))
        ok &= passed
    return ok


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--implementation", choices=PORTS, action="append")
    implementations = parser.parse_args().implementation or list(PORTS)
    outcomes = [run(implementation) for implementation in implementations]
    raise SystemExit(0 if all(outcomes) else 1)
