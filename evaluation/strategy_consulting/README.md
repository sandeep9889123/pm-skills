# Strategy consulting evaluation definitions

`scenarios.json` holds 30 behavioural case definitions for `pm-strategy-consulting`, mapped to the twelve adversarial scenario families in `reliability/STRATEGY_CONSULTING_SCENARIOS.md`. Every case starts as `NOT_RUN`. They are definitions, not results: no live-model run, score or pass rate is claimed.

To run them later, use the repository's evaluation protocol (`evaluation/BENCHMARK_PROTOCOL.md`): fresh sessions, first-run outputs, independent scoring, hard gates before rubric scores. Each case's `hard_failure` is the catastrophic outcome a scorer checks first.

Structural checks for this file run in `tests/test_strategy_consulting_contracts.py`.
