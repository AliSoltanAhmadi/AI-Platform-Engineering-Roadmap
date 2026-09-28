import argparse
import json

from scoring.challenge_scorer import MAX_ANSWER_LENGTH
from session import run_cli


def _args(state_path, *, level=None, answer=None, non_interactive=False):
    return argparse.Namespace(
        state_path=str(state_path),
        level=level,
        answer=answer,
        non_interactive=non_interactive,
        lang="en",
    )


def test_invalid_level_is_rejected_with_recovery_guidance(tmp_path):
    state_path = tmp_path / "progress.json"
    output = []

    code = run_cli(
        _args(
            state_path,
            level="novice",
            answer="docker pull nginx",
            non_interactive=True,
        ),
        output=output.append,
    )
    state = json.loads(state_path.read_text(encoding="utf-8"))
    rendered = "\n".join(output)

    assert code == 64
    assert state["level"] is None
    assert "What happened? The learning level was not selected." in rendered
    assert "What should I do now? Enter 1, 2, 3" in rendered


def test_very_long_challenge_answer_is_bounded_and_not_completed(tmp_path):
    state_path = tmp_path / "progress.json"
    output = []

    code = run_cli(
        _args(
            state_path,
            level="beginner",
            answer="x" * (MAX_ANSWER_LENGTH + 1),
            non_interactive=True,
        ),
        output=output.append,
    )
    state = json.loads(state_path.read_text(encoding="utf-8"))

    assert code == 2
    assert state["completed_lessons"] == []
    assert state["attempts"] == 1
    assert f"maximum {MAX_ANSWER_LENGTH} characters" in "\n".join(output)


def test_input_ending_mid_exercise_resumes_same_stage_on_next_launch(tmp_path):
    state_path = tmp_path / "progress.json"
    first_values = iter(["banana"])

    def first_input(_prompt):
        try:
            return next(first_values)
        except StopIteration as exc:
            raise EOFError from exc

    first_code = run_cli(
        _args(state_path, level="beginner"),
        input_fn=first_input,
        output=lambda _message: None,
    )
    interrupted = json.loads(state_path.read_text(encoding="utf-8"))

    second_values = iter(["1", "docker pull nginx"])
    second_code = run_cli(
        _args(state_path),
        input_fn=lambda _prompt: next(second_values),
        output=lambda _message: None,
    )
    resumed = json.loads(state_path.read_text(encoding="utf-8"))

    assert first_code == 130
    assert interrupted["current_lesson"] == "beginner-first-task"
    assert interrupted["completed_lessons"] == []
    assert second_code == 0
    assert resumed["completed_lessons"] == ["beginner-first-task"]
    assert resumed["attempts"] == 2
