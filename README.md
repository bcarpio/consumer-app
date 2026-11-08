# consumer-app

Tiny Python app used as the **consumer** repo in the OutcomeOps cross-repo
symbol-resolution test pair. Its producer is `shared-lib`.

`app/` imports and calls `shared-lib` functions across the repo boundary:

- `app/main.py` -> `shared_lib.math_utils.add`, `.multiply`, `shared_lib.string_utils.shout`
- `app/report.py` -> `shared_lib.math_utils.add`

Breaking any of those producer symbols should (once cross-repo resolution is
built) flag this repo as a downstream consumer.
