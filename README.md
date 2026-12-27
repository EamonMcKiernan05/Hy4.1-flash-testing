# HY4.1 Flash in DeepSeek Harness

I asked HY4.1 Flash to build interactive 3D scenes in the browser. I wanted to see how much it caught on its own, what I still had to point out, and how it checked its fixes.

**[Read my full technical review](REPORT.md)** · [Local Golden Hour Village](REPORT.md#golden-hour-village-on-local-maya-l) · [Project notes](REPORT.md#project-notes) · [Data guide](DATA.md)

![The 12 browser scenes I reviewed](figures/scenes.jpg)

I reviewed **11 hosted builds and one local Maya-L build**. The model issued 2,542 tool calls. Of those, 680 came after the first turn. My follow-ups ranged from a change of design in an engine room to a person walking through a bridge. I’ve separated those requests from tool failures and from interruptions to the model server.

## What’s here

- [Project briefs](briefs/) — 13 distinct objectives, including Croft, which I accidentally submitted twice and excluded from the results.
- [Revision data](data/revisions.csv) — first and later turns for the 12 projects in the review.
- [Session inventory](data/sessions.csv) — all 17 browser sessions, including the duplicate pair and three interrupted starts.
- [Feedback](data/feedback.csv) and [tool incidents](data/incidents.csv) — what I asked to change and what failed, with project codes and event numbers.
- [Figures](figures/) - selected browser captures, a closer look at water edges, the local village and a breakdown of tool calls.

The data describes these builds in a shared workspace. It isn’t a controlled ranking of models. I left Blender out and kept the source logs, raw conversations and session identifiers private in this edition.
