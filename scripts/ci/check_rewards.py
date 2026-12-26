"""Check the rewards of a local `harbor run` job.

Usage: python3 scripts/ci/check_rewards.py JOB_DIR --agent NAME --expect 1|0

Every trial in JOB_DIR (JOB_DIR/<trial>/result.json) must have finished
without an exception and scored exactly the expected reward. As upstream
validation does, any other value (fractional, boolean, missing) fails.
"""

import argparse
import json
import math
import os
import sys
from pathlib import Path


def trial_results(job_dir: Path) -> list[tuple[Path, dict]]:
    results = []
    for path in sorted(job_dir.glob("*/result.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        # The job directory also holds a job-level result.json; trials have these keys.
        if isinstance(data, dict) and "trial_name" in data and "agent_info" in data:
            results.append((path, data))
    return results


def exceptions(trial: dict) -> list[str]:
    found = [trial.get("exception_info")]
    found += [step.get("exception_info") for step in trial.get("step_results") or []]
    return [f"{e.get('exception_type')}: {e.get('exception_message')}" for e in found if e]


def reward(trial: dict) -> tuple[float | None, str | None]:
    rewards = (trial.get("verifier_result") or {}).get("rewards")
    if not rewards:
        return None, "no reward recorded"
    if "reward" in rewards:
        value = rewards["reward"]
    elif len(rewards) == 1:
        value = next(iter(rewards.values()))
    else:
        return None, f"several rewards and none named 'reward': {rewards}"
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        return None, f"reward is not a finite number: {value!r}"
    return float(value), None


def check(job_dir: Path, agent: str, expect: float) -> list[str]:
    trials = trial_results(job_dir)
    if not trials:
        return [f"{agent}: no trial result.json under {job_dir}"]
    failures = []
    for path, trial in trials:
        name = trial.get("trial_name") or path.parent.name
        errors = [f"trial raised {error}" for error in exceptions(trial)]
        value, problem = reward(trial)
        if problem:
            errors.append(problem)
        elif value != expect:
            errors.append(f"reward {value:g}, expected exactly {expect:g}")
        failures += [f"{agent} {name}: {error}" for error in errors]
        if not errors:
            print(f"{agent} {name}: reward {value:g} as expected")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("job_dir", type=Path)
    parser.add_argument("--agent", required=True)
    parser.add_argument("--expect", required=True, type=float, choices=[0.0, 1.0])
    args = parser.parse_args()

    failures = check(args.job_dir, args.agent, args.expect)
    for failure in failures:
        print(f"::error::{failure}")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        status = "❌ " + "; ".join(failures) if failures else f"✅ reward {args.expect:g}"
        with open(summary, "a", encoding="utf-8") as f:
            f.write(f"- **{args.agent}**: {status}\n")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
