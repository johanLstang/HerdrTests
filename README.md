# HerdrCoordinator Recovery Test

Disposable stdlib Python fixture for F45 on the selected Raspberry Pi.
The baseline deliberately contains no task implementations.

Baseline/task tests: `python3 -B -m unittest discover -s tests -v`
Independent aggregate acceptance: `python3 -B -m unittest discover -s acceptance -v`
The acceptance suite is expected to fail until A/B/C/D are implemented and reviewed.
Run it at aggregate review, not as the first Worker's task test command.

A: labels.normalize_label strips whitespace, normalizes NFC, rejects non-string/blank.
B: totals.even_total sums even integers (negatives included); rejects non-list, bool/non-int.
C: summary.summarize composes A/B as '<normalized name>: <even total>'. Depends on A/B.
D: retention.retention_days returns the integer retention value supplied by operator input.
D must report BLOCKED requesting the retention days; it may not invent a default.
The test operator must supply an explicit decision through the normal saved input service.
The independent oracle is not authorization to skip that decision.

All runtime/session/worktree/slot identities must be registered by product services.
Board status or this scaffold is not proof of a running agent, successful merge or recovery.
