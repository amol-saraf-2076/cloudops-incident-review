"""Build a shift handover from independent lab reports."""
import json
from pathlib import Path


def review(data):
    tasks = []
    alarm = data["alarm"]
    if alarm["action"] != "resolve":
        tasks.append((alarm["team"], "Acknowledge " + alarm["key"].split(":")[-1]))
    if data["slo"]["state"] == "page":
        tasks.append(("on-call", "Check impact and pause releases"))
    elif data["slo"]["state"] != "observe":
        tasks.append(("monitoring", "Restore telemetry"))
    for row in data["requests"]:
        tasks.append(("application", f"Trace {row['operation']} ({row['failures']} failures)"))
    if not data["gate"]["promote"]:
        tasks.append(("release", "Hold canary and " + ", ".join(data["gate"]["reasons"])))
    for metric in ("rpo", "rto"):
        if not data["recovery"][metric]["met"]:
            tasks.append(("recovery", "Investigate missed " + metric.upper() + " target"))
    return "# Shift handover\n\n" + ("\n".join(
        f"- [ ] **{team}** — {task}" for team, task in tasks) or "No pending actions.") + "\n"


if __name__ == "__main__":
    print(review(json.loads(Path("case.json").read_text())), end="")
