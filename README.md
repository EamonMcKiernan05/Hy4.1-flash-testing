# Hy4.1-flash-testing

## Browser scene audit · 26 December 2026

**[Read the full report](REPORT.md)** · [Session ledger](data/sessions.csv) · [Goal prompts](briefs) · [Local Village views](figures/village.jpg) · [Data guide](DATA.md)

This review covers the `Hy4.1 flash (sanitised)` workspace in DeepSeek Harness. It excludes Blender, the original workspace and the later Office tests. The archive covers 17 sessions. The main analysis uses 11 hosted builds and one local Maya-L build. The duplicated Croft trial and interrupted starts remain available for accounting, not scoring.

![Selected scene captures from the 12 reviewed projects](figures/scenes.jpg)

**What the logs show:** the model kept iterating and could test its changes. It also missed visible problems at water edges, under roofs and along walking routes. Of 2,542 calls, 680 came after the first turn. Most structured errors came from browser tooling. Some user changes were new preferences rather than defects.

**Limits:** these are shared-workspace observations, not a blinded model comparison. The original compressed and decoded logs, private messages, raw tool output, reasoning and full attachment archive are not included. Project briefs are research inputs, not instructions to execute. See [the next test protocol](OFFICE.md) for the separate Word and PowerPoint phase.
