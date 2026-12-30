# consumer-app

Tiny Python app used as the **consumer** repo in the OutcomeOps cross-repo
symbol-resolution test pair. Its producer is `shared-lib`.

`app/` imports and calls `shared-lib` functions across the repo boundary:

- `app/main.py` -> `shared_lib.math_utils.add`, `.multiply`, `shared_lib.string_utils.shout`
- `app/report.py` -> `shared_lib.math_utils.add`

Breaking any of those producer symbols flags this repo as a downstream
consumer.

## About

This is a synthetic test fixture for [OutcomeOps](https://github.com/bcarpio/outcome-ops-ai-assist), used to test cross-repo symbol resolution. It pairs with [`shared-lib`](https://github.com/bcarpio/shared-lib). Licensed under the [Apache License 2.0](LICENSE).
