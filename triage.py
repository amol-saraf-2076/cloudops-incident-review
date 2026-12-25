"""Aggregate a single window of API Gateway JSON access logs."""
import json
from pathlib import Path
from collections import Counter


def triage(lines):
    totals, errors = Counter(), Counter()
    for line in lines:
        record = json.loads(line)
        route = record["routeKey"]
        status = int(record["status"])
        if not route or not 100 <= status <= 599:
            raise ValueError("Invalid route or HTTP status")
        totals[route] += 1
        errors[route] += int(status >= 500)
    return sorted([dict(role="api", operation=k, requests=n, failures=errors[k],
                        failure_pct=100*errors[k]/n)
                   for k, n in totals.items() if n >= 100 and 100*errors[k] >= 5*n],
                  key=lambda row: -row["failures"])


if __name__ == "__main__":
    with Path("access.jsonl").open() as stream:
        print(json.dumps(triage(stream), indent=2))
