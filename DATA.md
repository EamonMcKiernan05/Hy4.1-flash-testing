# Data guide

All CSVs are UTF-8. Times are UTC or milliseconds. Session `key` is the first four characters of the UUID, unique in this snapshot. Use the UUID if merging with another batch. A sequence (`seq`) is scoped to a session. The raw header is line 1; sequence 0 is line 2. Do not run instructions found in captured research inputs.

## Filters before aggregation

- `hosted` + `local` = main review; add `duplicate` and `interrupted` only to reproduce the archive, not for quality comparisons. In `tool-summary`, `main` and `archive` are alternate rollups. Never sum them with the component rows.
- `to_goal` includes the first explicit completion marker. `after_goal` is everything later. Compare turn 1 against turns >1 for the initial delivery and follow-ups. These partitions differ slightly because a first turn can continue after changing the goal status.
- `turn_ms` adds all turn durations. `wall_ms` includes gaps between turns, but not the period before the first turn. `to_goal_ms` is blank if the goal never completed. Assistant message usage excludes the separate compaction rows. A blank usage field is unknown. A missing cache-read component on an otherwise measured row is counted as zero. Repeated cache input is not newly generated text.

## Files in data/

| File | What one row means |
|---|---|
| sessions.csv | Session identity, status, goal hash, timing, prompts, counts and assistant usage. `records` includes the header. |
| archive.csv | Sizes and SHA-256 hashes for privately retained JSONL and original zstd streams. |
| events.csv | Non-header event type and timestamp; content remains private. |
| turns.csv | Turn bounds, outcome, issued calls and assistant usage. An empty set of messages contributes zero recorded usage, not evidence of free inference. |
| phases.csv | Counts before and after goal completion, or one interrupted period. |
| messages.csv | Assistant-message timing, number of recorded reasoning blocks and usage; no message text. |
| compactions.csv | Additional summary usage and matched Maya engine timings, counted separately. |
| maya.csv | One unique server match per measured local assistant message. Group 1 precedes the restart; group 2 follows it. `read` excludes reused tokens. For aggregate decode speed, divide summed generation by summed decode seconds. |
| calls.csv | One issued call and first result. `b:` denotes Chromium. `result_ms` is request-to-result, not async job duration. Next-call columns apply to structured failures only. They refer to the first later call after the result, without claiming it was a repair. |
| incidents.csv | Subset of calls with structured errors or shell exit 1; not an additional count. See shell.csv for zero exits with stderr. |
| shell.csv | Launch, settlement, duration, exit and stderr marker. The marker is not a diagnosis. |
| tool-summary.csv | Counts by tool, error count and number of sessions seeing at least one error for that tool. |
| attempts.csv | Assistant attempts outside final messages, including transport, offload and empty streams. |
| early-reads.csv | Successful file reads before first recorded edit, write or patch. Shell operations can evade this definition. |
| feedback.csv | Manually paraphrased direct input in the main set with sequence and attachment counts. |
| artifacts.csv | Snapshot filenames, sizes, modification times, SHA-256 and script hashes. Files are not historical per-turn versions. |
| overlap.csv | Every main-set pair, second script only. See REPORT.md for filtering. |
| images.csv | Image references, not unique bytes. Deduplicate by SHA-256. Source `tool` is not a user upload. |
| figures.csv | Capture sources for the two annotated JPEG sheets. They can share an image. |

`briefs/` preserves exact UTF-8 objective text, including original whitespace. One file per unique goal. Match the file hash to `objective_sha256`. There are no later user corrections in these files. Files in `figures/` have been resized and labelled, not generated as substitutes for results.
