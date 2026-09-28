# Mandatory Test Matrix

Verified on 2026-09-28. The targeted matrix run completed with `103 passed`.

| Required scenario | Primary executable evidence | Result |
|---|---|---|
| Fresh install and direct `learn start` | `test_t001_installer.py::test_fresh_powershell_installs_and_runs_learn_commands` | Pass |
| All three levels and invalid level | `test_t008_level_path.py::test_session_starts_at_the_challenge_for_the_selected_level`; `test_mandatory_matrix.py::test_invalid_level_is_rejected_with_recovery_guidance` | Pass |
| Empty, wrong, incomplete, correct, and very long answers | `test_t004_scoring.py::test_scoring_acceptance_table`; `test_t002_orchestration.py`; `test_mandatory_matrix.py::test_very_long_challenge_answer_is_bounded_and_not_completed` | Pass |
| Hint, retry, remediation, and successful completion | `test_t005_learning_loop.py` | Pass |
| Input ends mid-exercise and next launch resumes | `test_mandatory_matrix.py::test_input_ending_mid_exercise_resumes_same_stage_on_next_launch` | Pass |
| Duplicate progress prevention | `test_t006_progress_model.py::test_completion_quiz_result_and_resume_are_idempotent` | Pass |
| Missing content and invalid JSON/schema | `test_t008_level_path.py::test_missing_content_returns_actionable_roadmap_instead_of_dead_end`; `test_t009_lesson_quiz.py`; `test_persist.py::test_progress_store_graceful_bad_json` | Pass |
| Read-only storage | `test_persist.py::test_progress_save_readonly_is_controlled`; `test_readonly_legacy_record_loads_without_being_marked_corrupt` | Pass |
| In-scope and out-of-scope roadmap questions | `test_t010_roadmap_explorer.py`; grounded Ollama routing in `test_t012_ollama.py` | Pass |
| Ollama available, Ollama unavailable, vLLM, and deterministic offline fallback | `test_t012_ollama.py`; `test_t013_fallback_vllm.py` | Pass |
| Persian/Unicode in supported launchers | `test_t015_beginner_ux.py::test_farsi_unicode_survives_supported_windows_launchers`; PowerShell 7 CI matrix in `.github/workflows/quality.yml` | Pass |

The very-long-answer case now has an explicit 4096-character challenge limit. The invalid-level and exact mid-exercise interruption/resume cases were added during this audit because earlier coverage was indirect.
