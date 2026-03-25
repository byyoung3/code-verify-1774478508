import json
import subprocess
import time
from typing import Any

import weave

# Fixed: replaced "your-team" placeholder with actual W&B entity
weave.init("byyoung3/clawteam-openclaw")

@weave.op()
def run_clawteam(args: list[str]) -> dict[str, Any]:
    started = time.time()
    proc = subprocess.run(
        ["clawteam", "--json", *args],
        capture_output=True,
        text=True,
    )
    latency_ms = round((time.time() - started) * 1000, 2)

    if proc.stdout.strip():
        try:
            stdout = json.loads(proc.stdout)
        except json.JSONDecodeError:
            stdout = proc.stdout
    else:
        stdout = None

    return {
        "args": args,
        "returncode": proc.returncode,
        "latency_ms": latency_ms,
        "stdout": stdout,
        "stderr": proc.stderr.strip(),
    }

@weave.op()
def snapshot_team(team_name: str) -> dict[str, Any]:
    return {
        "config": run_clawteam(["config", "show"]),
        "tasks": run_clawteam(["task", "list", team_name]),
        "workspaces": run_clawteam(["workspace", "list", team_name]),
        "board": run_clawteam(["board", "show", team_name]),
    }

if __name__ == "__main__":
    report = snapshot_team("research-demo")
    print(json.dumps(report, indent=2))
