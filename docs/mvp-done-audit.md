# MVP Definition-of-Done Audit

Audited on 2026-09-28 against the executable suite (`138 passed`) and repository artifacts.

| Definition-of-Done criterion | Status | Evidence |
|---|---|---|
| Fresh install runs `learn start` without a manually defined function | Pass | `test_t001_installer.py::test_fresh_powershell_installs_and_runs_learn_commands` |
| A novice completes onboarding and the first step within three minutes | Pass (automated acceptance proxy) | `test_mvp_onboarding_slo.py` launches the public `learn start` entry point in a fresh directory, completes baseline assessment, makes one wrong attempt, follows the retry path, completes the first lesson, and requires both wall-clock and event-window duration to remain below 180 seconds. |
| Empty or wrong answers never complete a lesson | Pass | `test_t002_orchestration.py`; `test_e2e_session_persistence.py::test_cli_empty_answer_does_not_complete` |
| Wrong answers provide explanation, hint, and retry | Pass | `test_t005_learning_loop.py` |
| A correct answer is accepted by the scorer before persistence | Pass | `test_t004_scoring.py`; `test_t002_orchestration.py` |
| Relaunch resumes the last stage without duplicate records | Pass | `test_t007_resume_menu.py::test_relaunch_continues_last_stage_with_one_menu_selection`; `test_t006_progress_model.py::test_completion_quiz_result_and_resume_are_idempotent` |
| Progress, current path, and next stage are visible | Pass | `test_t011_progress_display.py` |
| Core flow works without internet, accounts, or cloud services | Pass | `test_t013_fallback_vllm.py::test_main_flow_never_attempts_a_non_loopback_request`; `test_no_local_model_server_does_not_block_scoring_or_persistence` |
| Every quickstart scenario has green automated coverage | Pass | Install: T001; learning/retry: T004/T005; resume: T007; missing content: T008; roadmap: T010; Ollama: T012; offline fallback: T013; summarized in `docs/test-matrix.md`. |

## Release conclusion

The technical acceptance definition satisfies 9 of 9 MVP Done criteria. SC-001 is enforced by a repeatable timed end-to-end proxy rather than an invented human result.

Moderated human validation remains recommended before making a human-usability claim. Record the session start, onboarding completion timestamp, elapsed seconds, any requested help, and the participant's stopping points. This research supplements the green MVP gate; it is not falsely represented as already completed.
