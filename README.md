# CloudOps incident review

Combine five operational reports into an owner-by-owner shift handover.

## Run locally

Use Python 3.11 or newer with the standard library. The sample uses synthetic data.

    python review.py
    python -m unittest -v

## Sample output

```text
# Shift handover

- [ ] **application** — Acknowledge api-errors
- [ ] **on-call** — Check impact and pause releases
- [ ] **application** — Trace POST /checkout (12 failures)
- [ ] **release** — Hold canary and review window 2
- [ ] **recovery** — Investigate missed RPO target
```

## Exercise

Read case.json beside handover.md. A canary window fails latency checks, checkout failures cross the traffic threshold and a separate recovery exercise misses its RPO. These are independent observations. No common root cause has been proven.

## Operational notes

Start with customer impact, pause promotion and compare release timestamps with request traces. Assign a separate recovery follow-up. Record the incident owner and next update time before shift change. The tool drafts Markdown locally and sends no messages.

## Where the inputs come from

```mermaid
flowchart TD
    A[CloudWatch alarm] --> H[Incident review]
    B[API Gateway access logs] --> H
    C[SLO burn] --> H
    D[Canary gate] --> H
    E[Recovery scorecard] --> H
    H --> F[Markdown shift handover]
```

The bundled case runs independently. The portfolio-level replay.py checks the case against fresh outputs from the four sibling projects and this repository’s API Gateway sample.

## Reproduce the API Gateway findings

Run `python triage.py` to aggregate the synthetic API Gateway access logs in access.jsonl. Of the 400 requests, 200 target POST /checkout and 12 of those return a server error. This gives a 6% error rate for the checkout route. GET /status has no failures. Routes with fewer than 100 requests or less than 5% server errors are excluded. Review low-volume routes separately.
