import json
import subprocess
from datetime import datetime
from pathlib import Path
from time import perf_counter


REPO_ROOT = Path(__file__).resolve().parents[2]
ONBOARDING_SLO_SECONDS = 180


def test_fresh_beginner_onboarding_and_first_step_complete_under_three_minutes(tmp_path):
    # This is the executable SC-001 proxy: only the public `learn start` entry point,
    # a fresh working directory, and answers a novice can reach after the displayed hint.
    answers = [
        "1",  # Continue
        "1",  # Beginner
        *("A" for _ in range(10)),  # Non-blocking baseline assessment
        "docker build nginx",  # Deliberate first mistake to exercise guidance
        "docker pull nginx",  # Correct retry after the hint
    ]
    started = perf_counter()
    result = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(REPO_ROOT / "learn.ps1"),
            "start",
        ],
        input="\n".join(answers) + "\n",
        capture_output=True,
        text=True,
        cwd=str(tmp_path),
        timeout=ONBOARDING_SLO_SECONDS,
    )
    wall_seconds = perf_counter() - started

    state_path = tmp_path / ".local" / "state" / "progress.json"
    event_path = tmp_path / ".local" / "state" / "progress.events.jsonl"
    state = json.loads(state_path.read_text(encoding="utf-8"))
    events = [json.loads(line) for line in event_path.read_text(encoding="utf-8").splitlines()]
    onboarding_started = next(
        event for event in events if event["event_type"] == "onboarding_started"
    )
    onboarding_completed = next(
        event for event in events if event["event_type"] == "onboarding_completed"
    )
    event_seconds = (
        datetime.fromisoformat(onboarding_completed["timestamp"])
        - datetime.fromisoformat(onboarding_started["timestamp"])
    ).total_seconds()

    assert result.returncode == 0, result.stderr
    assert state["completed_lessons"] == ["beginner-first-task"]
    assert state["attempts"] == 12  # 10 baseline answers + wrong retry + correct retry
    assert "Hint:" in result.stdout
    assert "Correct. Progress saved." in result.stdout
    assert 0 <= event_seconds < ONBOARDING_SLO_SECONDS
    assert wall_seconds < ONBOARDING_SLO_SECONDS
    print(
        f"SC-001 onboarding: wall={wall_seconds:.3f}s, "
        f"event_window={event_seconds:.3f}s, limit={ONBOARDING_SLO_SECONDS}s"
    )
