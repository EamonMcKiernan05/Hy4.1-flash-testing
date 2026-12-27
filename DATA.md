# Reading the data

I use `P01`–`P12` for the reviewed projects and `X01`–`X05` for excluded sessions. These codes are specific to this dataset. They replace the original session identifiers. A sequence number (`seq`) is meaningful only with its project code. All tables are UTF-8 CSV files.

## How I counted

- **Which rows:** I filtered [sessions.csv](data/sessions.csv) to `hosted` and `local` for the main results. `duplicate` and `interrupted` are for archive accounting only. In `tool-summary`, `main` and `archive` are alternate totals, not extra observations.
- **Which stage:** `to_goal` includes the first explicit completion marker. `after_goal` is everything later. I used turn 1 versus turns 2 and above for [the revision chart](figures/turn-calls.png). These splits differ by one call in P10.
- **What failed:** I counted non-empty `error` fields in the call table. I checked shell exit codes independently. A later error-free call is not necessarily a successful repair.
- **What the model read:** `input_fresh` excludes `input_cache_read`. I added both to `output` to check each measured `total`. I treated an omitted cache component as zero when the other figures were recorded. Blank usage is unknown. Summary requests sit outside the assistant-message totals.
- **My follow-ups:** I counted direct inputs, not the original goals or messages inserted by Harness. A resubmission counts as another message but not necessarily a new problem.

## Files in data/

| File | What one row means |
|---|---|
| sessions.csv | Project code, status, goal hash, input counts, counts and assistant usage. `records` includes the header. |
| archive.csv | Sizes and SHA-256 hashes for privately retained JSONL and original zstd streams. |
| events.csv | Non-header event type and sequence number; content remains private. |
| turns.csv | Start and end event numbers, outcome, issued calls and assistant usage. An empty set of messages contributes zero recorded usage, not evidence of free inference. |
| revisions.csv | One reviewed project. `all_tool_images` covers all turns, excluding my uploads. I summed calls, structured errors and usage for the first turn and later turns separately. `pre_goal_image_results` counts tool images with `seq` below `goal_seq`. |
| phases.csv | Counts before and after goal completion, or one interrupted period. |
| messages.csv | Assistant-message sequence, number of recorded reasoning blocks and usage; no message text. |
| compactions.csv | Additional summary usage, counted separately. |
| maya.csv | One server match per measured local assistant message. Filter to P12 for the village; X02 is excluded. Group 1 precedes the restart; group 2 follows it. `read` excludes reused tokens. |
| calls.csv | One issued call and first result. `b:` denotes Chromium. Next-call columns apply to structured failures only. They refer to the first later call after the result, without claiming it was a repair. |
| incidents.csv | Subset of calls with structured errors or shell exit 1; not an additional count. See shell.csv for zero exits with stderr. |
| shell.csv | Launch event, settlement event, exit and stderr marker. The marker is not a diagnosis. |
| tool-summary.csv | Counts by tool, error count and number of sessions seeing at least one error for that tool. |
| attempts.csv | Assistant attempts outside final messages, including transport, offload and empty streams. |
| early-reads.csv | Successful file reads before first recorded edit, write or patch. Shell operations can evade this definition. |
| feedback.csv | Manually paraphrased direct input in the main set with sequence and attachment counts. |
| artifacts.csv | Snapshot filenames, sizes, SHA-256 and script hashes. `first_script_bytes` counts the original first script body, including whitespace but not the enclosing tags. Files are not historical per-turn versions. |
| overlap.csv | Every main-set pair, second script only. See REPORT.md for filtering. |
| images.csv | Image references, not unique bytes. Deduplicate by SHA-256. Source `tool` means a tool result rather than one of my attachments. |
| figures.csv | Source image hashes for the three annotated sheets and two alternative cover crops. A capture can appear in multiple figures. |

`briefs/` preserves exact UTF-8 objective text, including original whitespace. One file per unique goal. Match the file hash to `objective_sha256`. There are no follow-up requests in these files. Files in `figures/` have been resized, labelled and framed, not generated as substitutes for results. The selected tool captures used to rebuild those sheets sit in `figures/src/`. `scripts/gen_figures.py` reads those captures, plus [revisions.csv](data/revisions.csv) and [sessions.csv](data/sessions.csv) for the chart.

## Reproducing selected findings

I added derived flags rather than sharing tool arguments or local paths. Filter `calls.csv` to the twelve P codes before calculating rates. Blank flags mean the field does not apply to that tool.

- `patch_markers` counts lines starting with `@@` in `apply_patch`. Exclude `PATCH_SYNTAX` before grouping patches by size. Count `FS_PATCH_MISMATCH` in each group; the denominator includes all non-syntax calls in that size band.
- `mixed_edit_fields` is 1 when a patch call also contains both `old_string` and `new_string`. Compare with the error and next-tool fields.
- `browser_output_image` is 1 when a `read_image` argument points into the Harness browser-output folder. Filter to empty errors and count distinct project codes. This is a narrow check, not a complete filesystem audit.
- In `images.csv`, count `source=tool` for the whole session, then restrict to rows with `seq < goal_seq` from `sessions.csv` for the pre-goal count. Count references, not distinct hashes.
- In `overlap.csv`, rank `same_distinct_lines` and `longest_filtered_block` separately. The largest pairs differ.
- Both cover options come from the same 1280 × 800 P12 image at event 1111. The wide crop retains rows 32 through 543; the 16:9 alternative retains rows 32 through 751. Those crops are then framed on the charcoal-and-gold canvas in `figures/cover.jpg` and `figures/cover-16x9.jpg`. The [chart](figures/turn-calls.png) is computed from [revisions.csv](data/revisions.csv), not a tool capture. Rebuild the published figures with `python3 scripts/gen_figures.py`.

## Example: the water fix

I filtered `feedback.csv` to P06 and found my request at 778. In `calls.csv`, the same code and `call_seq` 791 locate the edit. In `figures.csv`, `water-edges` links P06 to results 752 and 854. The attachment hashes match `images.csv`, not the resized composite. The original commands, source logs and screenshots outside the selected views stay private. The tables let me reproduce counts and locate events, not replay the whole session.
