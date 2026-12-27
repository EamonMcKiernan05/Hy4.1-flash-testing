# HY4.1 Flash in DeepSeek Harness: what happened after the first build?

**26 December 2026 · Browser scenes only · Evidence cut 23:59:12 UTC**

The model could build a convincing scene and then miss something obvious when the camera moved. Flying Boat had water with no visible sides. Weather Island had inverted roofs and a transparent underside. In the local village, a pedestrian walked through the bridge rather than over it. These were user observations after Harness had marked the goal complete.

The most useful distinction is between **getting a scene running** and **getting it right from every view**. Across the 12 projects reviewed, 680 of 2,542 calls came in later turns. Those turns accounted for 38.7% of reported assistant-message tokens. Some of that work was new art direction. It would be wrong to call all of it rework, or to call every first pass a failure.

![Twelve later scene views with references to the original results](figures/scenes.jpg)

*Selected captures from the recorded runs, not fresh renders. Each label gives a session key and a result sequence. A later capture is not necessarily the final file or a matched before/after view.*

## Which sessions count?

The new `Hy4.1 flash (sanitised)` workspace contained **25 sessions**. Eight Blender sessions were left out of the export and analysis. The remaining 17 records of work represent 13 distinct objective texts. Fourteen sessions reached an explicit goal-complete event. All 14 corresponding HTML files were present and had distinct hashes at the snapshot.

- **Main set: 12 projects.** Eleven used the hosted `hy41-flash` route (`hy4-flash-dev-1215`). Golden Hour Village used local `maya` (`hy4.1-flash`). Each counts once. These were different briefs, not a controlled comparison of providers or model precision.
- **Croft: testing error.** The tester accidentally submitted the same goal to two sessions. Both logs survived. Both wrote to the same file four seconds apart. Neither counts in the main figures. The prompt counts once in the inventory. No conclusion about model intent follows from this.
- **Three interrupted attempts** remain in the archive, not the main figures. They are listed at the end. Do not divide 14 by 17 to estimate model reliability.

## Time and work per project

Times are **minutes:seconds**. Goal time runs from the first turn start to the first explicit goal completion. Turn time sums all start-to-end intervals, including tool waits and failed turns, excluding gaps between turns. Later calls start in turn 2. Errors are structured tool errors only. An input is a direct user message, not the original goal or a Harness reminder. Click a project for the exact original prompt.

| Project | Key | Goal | Turn time | Calls | Later | Errors | Inputs | Output tokens |
|---|---|---|---|---|---|---|---|---|
| [Pagoda](briefs/sky-temple.txt) | da35 | 131:48 | 159:04 | 243 | 74 | 12 | 1 | 156,227 |
| [Weather Island](briefs/island-weather.txt) | 6606 | 90:46 | 119:36 | 244 | 59 | 7 | 1 | 167,869 |
| [Ship Engine Room](briefs/ship-engine-room.txt) | 744f | 51:35 | 58:23 | 165 | 23 | 7 | 1 | 142,698 |
| [Lifeguard Hut](briefs/lifeguard-hut.txt) | a50b | 62:07 | 73:02 | 185 | 30 | 7 | 1 | 145,800 |
| [Flying Boat Picnic](briefs/flying-boat-picnic.txt) | 70dc | 40:40 | 64:26 | 141 | 49 | 6 | 2 | 130,572 |
| [Clapwater Bastion](briefs/clapwater-bastion.txt) | 63a2 | 40:59 | 48:01 | 159 | 17 | 6 | 1 | 110,710 |
| [Clover](briefs/clover-amphitheatre.txt) | 7405 | 42:09 | 47:17 | 151 | 12 | 12 | 1 | 116,049 |
| [Rain Bells](briefs/rain-bells-of-the-hill-school.txt) | 68aa | 40:17 | 59:24 | 161 | 40 | 12 | 1 | 123,823 |
| [Beach under the Glacier](briefs/beach-under-the-glacier.txt) | afeb | 67:16 | 120:44 | 355 | 117 | 20 | 4 | 212,563 |
| [Ceiba’s Blue Window](briefs/ceibas-blue-window.txt) | 6592 | 74:36 | 112:15 | 303 | 68 | 5 | 2 | 169,442 |
| [Chestnut](briefs/chestnut-switchbacks.txt) | cbaa | 46:17 | 56:55 | 171 | 20 | 10 | 1 | 114,067 |
| [Golden Hour Village](briefs/golden-hour-village.txt) | a2e3 | 52:54 | 128:52 | 264 | 171 | 10 | 4 | 171,366 |

The hosted median was **51:35 to goal**, **64:26 in turns** and **171 calls**. Runs overlapped. In particular, Weather Island, Ship, Lifeguard and Flying Boat all started between 18:22 and 18:24 UTC. Summing their times does not give the duration of the test day. Approval waits, browser contention and different briefs also make this a poor inference-speed benchmark.

Every main project received a later message. The tester sent 20 such messages and 21 images. A message is not necessarily a new turn: Glacier received two messages in its second turn. Counting from the exact goal marker gives 681 later calls. Counting from the end of turn 1 gives 680. The difference is Ceiba’s `present` call at 1203, before the user requested changes.

## What kept going wrong?

### The camera hid weak geometry

Six hosted scenes had explicit feedback about water edges, gaps, missing sides or depth: Weather Island, Lifeguard, Flying Boat, Clapwater, Glacier and Ceiba. This is a manual coding of the comments, not a count of all scenes with water. Rain Bells’ reflectivity preference and Village’s river routing are outside this count.

Two failure patterns stand out. First, a surface can read correctly from above but look paper-thin when the camera drops. Second, motion can break something that looks right in a still: clovers swing through a wall, waves expose the seabed and walkers cut through objects. Pagoda and Weather Island also both needed roof work. A useful acceptance pass would include a low orbit, underside, waterline close-up, and a full movement cycle with the same camera before and after the edit.

**Glacier is the clearest regression.** It had the most calls (355), the most direct image feedback (9 images) and four user messages. After two reports about the shoreline, the tester said the next change exposed the sand and made reflections worse. The final runtime check was clean. It cannot establish that the shoreline looked right. The last recorded judgement from the tester was a request, not an acceptance.

### Most tool errors came from browser checks

There were **114 structured errors in 2,542 calls (4.5%)**. Browser tools accounted for 87 of them (76.3%), despite being 674 of the calls. The 11 hosted projects contributed 104 errors across 2,278 calls. Village had 10 across 264. This is a tool-use profile, not a model accuracy score.

| Tool or group | Calls | Errors | Error rate |
|---|---|---|---|
| All Chromium tools | 674 | 87 | 12.9% |
| ↳ run_code_unsafe | 379 | 70 | 18.5% |
| ↳ take_screenshot | 53 | 8 | 15.1% |
| apply_patch | 260 | 18 | 6.9% |
| edit | 573 | 5 | 0.9% |
| write | 101 | 0 | 0.0% |
| read_image | 309 | 2 | 0.6% |
| pwsh launch | 385 | 0 | 0.0% |
| update_goal | 13 | 1 | 7.7% |

The indented browser rows are subsets. The full breakdown is in [tool-summary.csv](data/tool-summary.csv).

- **Timeouts:** 38 browser errors had code `MCP_TIMEOUT`. Another 22 of 49 `MCP_TOOL_ERROR` results contained timeout wording. The 38 explicit timeouts had a median wait of 60.0 seconds. They consumed 38.1 summed call-minutes, not necessarily 38.1 extra minutes of elapsed time. A timeout does not prove the page operation never ran.
- **Wrong execution context:** both Pagoda (636) and Ship (294) tried `require` where it was not defined. Village (750) tried to access `villagers` without a visible binding. Some checks failed before they could test the scene.
- **Recovery:** after 87 browser errors, the next issued call used a different tool 34 times, changed arguments on the same tool 48 times and repeated the tool and arguments exactly 5 times. The next call returned without a structured error 74 times. This measures a change of approach or a clean call, not a confirmed fix. Only calls issued after the error result count.

### Patch formatting is a repeatable model-side miss

All six `PATCH_SYNTAX` errors combined a patch input with `old_string` and `new_string` fields from the direct edit interface. They occurred in Weather Island, Lifeguard, Clover and Rain Bells. Three immediate retries used a corrected patch and three switched to `edit`; none of those next calls returned a structured error. The JSON itself parsed in every case. This is a tool-format issue, not a broken JSON stream.

**Patch size also mattered in this sample.** Excluding syntax errors, the context mismatch counts were 3/154 for one or two `@@` markers (1.9%), 3/65 for three to five (4.6%) and 5/27 for six or more (18.5%). Eight zero-marker attempts had no mismatch. Larger patches may also be harder tasks; the data do not prove causation. After the 11 mismatches, the next action was read/search six times, patch four times and direct edit once. A practical rule is to reread the target and split changes when several regions have moved.

### A successful shell launch is not a successful command

All 385 main PowerShell launches returned without a structured tool error. **14 commands exited 1.** Six were Glacier diagnostic scripts, three Pagoda inspections, and one each in Weather Island, Ship, Lifeguard, Rain Bells and Chestnut. Pagoda 169 actually produced the HTML before its inspection failed. Rain Bells 623 returned no useful explanation. Three zero-exit jobs still emitted meaningful error text: Flying Boat 685 and Glacier 1570/1706. The latter were failed image crops. These are separate observations, not 17 broken builds.

The model also showed useful persistence. Ship changed Python runtime when an image comparison failed. Clapwater checked edge movement against the seabed. Flying Boat eventually counted top and bottom side vertices. These are better tests than relying on a blank console, provided they address the original complaint.

## Was another model’s work used?

**I found no explicit tool command to open, import or copy a competing model’s workspace, including Kimi, in this batch.** I did find substantial reuse *inside* the selected workspace. Those findings can both be true. The scope is the recorded calls, not a system-wide filesystem trace. Names and parent paths were checked in normalised arguments, including shell and browser code. Dynamically constructed paths cannot be ruled out.

1. **Shared starting files.** Ten of the 11 hosted runs read `build.ps1` before the first recorded write/edit/patch. Eight also read existing source files. Weather Island read core and water code at 48–64. Ceiba later read Weather Island’s own water module at 44. A shell could also write files, so this is a defined indicator, not a complete reconstruction of the filesystem.
2. **Shared code in saved outputs.** The 11 hosted HTML files have a byte-identical 669,657-byte first script containing the Three.js licence. That library is not evidence of solution copying. Comparing the second scripts separately, Weather Island and Ceiba shared 163 distinct filtered lines, with a longest continuous match of 14 filtered lines beginning in camera projection. That supports common scaffolding, not a wholesale copy. See [overlap.csv](data/overlap.csv) and the method below.
3. **Shared browser.** Flying Boat 153 and Weather Island 241 showed Lifeguard stack traces. Chestnut 174 pointed at Glacier and 204 at Ceiba. An exception in another tab is not evidence that the current project threw it, or that its code was copied. Later checks often targeted pages by URL or opened new contexts. Separate browser profiles would make this much easier to audit.
4. **Literal folder rule.** The briefs prohibited looking outside the workspace. Seven hosted sessions successfully read images in the Harness browser-output directory outside it. Ship 690 also used an external Python runtime. These are not competing project builds, but the literal file boundary was not airtight. A prompt saying “sanitised” is no substitute for isolation.

For a clean rerun, create one directory per attempt, seed only permitted libraries, record the starting files, and give each run its own browser context. Preserve the first delivered HTML before asking for improvements. This archive can reconstruct the conversation; a final file hash alone cannot reconstruct every intermediate file.

## Golden Hour Village: local HY4.1 Flash

**The local quant held up well in the tester’s judgement, with detailed direction.** The village became a scene worth showing, not a first-prompt success. The tester described talking through changes, giving specific corrections and using screenshots to guide follow-up work. The narrow river, warm windows and market stalls are visible in the later views. The strongest evidence of iteration is not just the lighting. It is the shift from “the person walks through the bridge” to checks that compare walking height with the bridge deck.

![Six recorded camera angles from the local village session](figures/village.jpg)

*The direct Village messages contain text only. There are 33 tool-returned images in this log; the 21 images attached to direct user messages in the main set belong to hosted sessions. The tester’s account describes the feedback process, not a claim that every screenshot was uploaded into this particular chat. The stills do not establish collision-free motion or parity with full precision.*

### Which model actually ran?

The tester recalled Maya-XL. The records support **Hy4.1-Flash-Maya-L in the Maya engine**. DSH initially selected a hosted route, switched to `maya` before the first request, and recorded `maya / hy4.1-flash` for all 250 assistant messages. The Maya server log identifies the L pack on both sides of the restart, with two GPUs and context 262,144. Each of those 250 messages matched a unique server row in order, on prompt length, reused input, newly read input and generated count. The two extra summary requests matched as well. The first prompt had 16,652 input tokens with no reuse and produced 73 tokens. No matching evidence pointed to XL. This identifies the pack; it is not an independent inspection of the weight files.

### How the result changed

- **20:29:50–21:22:45 UTC:** the first goal took 52:54 by millisecond timestamps. The early views already had a distinct silhouette, warm lighting and reflections. The first turn used 93 calls. Goal completion did not catch the short river, sunken church, floating objects or bridge crossing.
- **493 and 584:** the same detailed feedback appears twice. The first correction turn ended with the server stopping. Two following turns ended in connection refusal. Sixteen transport attempts are not sixteen separate human prompts. The fifth turn completed after recovery. Do not treat a resubmission during a restart as a new quality complaint.
- **848:** the paths were meant to terminate at the outer paved ring, not converge on the well. The tester also called out a house overlapping the church, a path entering the wheat field and the river shape. Calls in this phase led to the overhead and extended-river views at results 1020 and 1111. An apparently clean finish at 1129 still missed pedestrian collisions.
- **1137:** the tester requested clearance around the well, stalls, people, buildings and fences, longer paths, more trees and a larger field. At 1304 a six-second diagnostic reported minima of 1.05 for obstacles, 3.35 for fences and 0.92 for peers in scene units, with no flagged low-terrain samples. At 1359 a bridge check reported matching deck and walking heights of 0.66 above a water level of −0.95. These are the build’s own samples. An edit at 1414 came later, followed by a reload, zero logged warnings/errors at 1424 and a ready state at 1429. The final turn ended at 23:58:55.

| Turn | Start UTC | End UTC | Duration | Outcome | Calls | Message tokens |
|---|---|---|---|---|---|---|
| 1 | 20:29:50 | 21:23:05 | 53:14 | completed | 93 | 8,925,605 |
| 2 | 22:26:10 | 22:38:50 | 12:39 | error | 16 | 2,582,275 |
| 3 | 22:44:38 | 22:45:07 | 0:29 | error | 0 | 0 |
| 4 | 22:47:36 | 22:48:06 | 0:30 | error | 0 | 0 |
| 5 | 22:49:03 | 23:08:46 | 19:43 | completed | 40 | 7,965,192 |
| 6 | 23:11:30 | 23:32:57 | 21:26 | completed | 56 | 5,484,980 |
| 7 | 23:38:05 | 23:58:55 | 20:50 | completed | 59 | 4,992,662 |

**209:04 elapsed, 128:52 in turns, 75:37 of that in later turns.** The later turns accounted for 171 of 264 calls (64.8%) and 70.2% of message tokens. That includes interrupted work. The server’s 250 matched response rows recorded 171,366 generated tokens over 4,778.3 seconds of decode time, or 35.86 tokens/s in aggregate. This excludes prompt processing, context summaries, tool work and human pauses. It is not end-to-end throughput.

The Village used a CDN for Three.js, which its prompt allowed. The other main builds embedded the library. Village was not a matched local-versus-hosted test. A defensible conclusion is that this quantised model produced a result the tester liked after specific direction. This does not measure how much quality quantisation retained.

## Token accounting and operational interruptions

These are additive totals from assistant-message usage fields. The cache column is **repeated context**, not newly authored content. All 2,879 usage-bearing message rows satisfy `total = inputTokens + cacheReadTokens + outputTokens`, counting missing cache fields as zero. Do not add the total column to its components. No prices or provider invoice are implied.

| Set | Fresh input | Cache reads | Output | Total |
|---|---|---|---|---|
| Hosted main • 11 | 6,076,428 | 387,660,032 | 1,589,820 | 395,326,280 |
| Village • 1 | 609,577 | 29,169,771 | 171,366 | 29,950,714 |
| Main • 12 | 6,686,005 | 416,829,803 | 1,761,186 | 425,276,994 |
| Croft pair • excluded | 525,037 | 61,518,848 | 265,715 | 62,309,600 |
| Interrupted • excluded | 151,217 | 1,291,068 | 34,633 | 1,476,918 |
| All exported • 17 | 7,362,259 | 479,639,719 | 2,061,534 | 489,063,512 |

- Cache reads represent 98.4% of input volume in the main set. The 12 projects generated 1,761,186 output tokens, not 425 million. The large number measures repeated request volume. The 11 hosted projects alone generated 1,589,820 output tokens. Billing needs the actual route’s tariff, including any cache prices.
- Village alone recorded two context-window exceptions (864, 1201). Harness compacted the context, meaning it summarised earlier work for subsequent requests. The two separate summary events (870, 1203) add 227,272 fresh input, 135,391 reused and 6,774 generated tokens. **Including summaries: Village 30,320,151; main 425,646,431; exported 489,432,949** reported tokens. One interrupted Weather message (23aa:119) had no usage. Missing is not measured zero.
- The archive contains 44 attempt records. Hosted runs account for 22 image-offload requests (Weather 8, Ceiba 12, Flying Boat 2) and the Weather idle timeout. Village has 16 transport errors, one server-stop error and the two context exceptions. Two interrupted attempts had empty streams. These are separate from tool results. No nonzero usage was found in the attempt stream usage entries. Do not sum streamed copies of final usage.
- Local tokens are not purchased API tokens. For a later equivalent-cost estimate use separate rates per million for fresh input, cached input and output. Confirm definitions against the provider and date. Do not add an estimated price to a billed amount for the same request.

## Project incident index

Sequence numbers below are local to each full session UUID. A call number points to its request. [Calls](data/calls.csv) supplies result and job sequence numbers. These are reconstructed checks, not an independent play-through of every scene.

### Pagoda — Roof construction

`da35f455-40de-48eb-b352-fb531902b810` · `sky-temple.html` · goal 949 · 243 calls · 12 tool errors · 49 shell jobs · 31 image results

The earlier attempt stopped during dependency setup. Here, patch 125 targeted a file that did not exist yet. Command 169 built the HTML, then failed while checking a substring. Browser probes 636 and 641 assumed Node features the browser did not provide.

At 964 the tester flagged the small huts, not the main pagoda. The agent rebuilt the roofs, saved detail views (1325; results 1331–1341) and exercised sound activation at 1350. The audio check is evidence of interaction, not roof geometry. Inspect subordinate buildings at the same zoom as the focal building.

**Error mix:** `MCP_TOOL_ERROR` × 8, `FS_PATCH_MISMATCH` × 3, `FS_NOT_FOUND` × 1.

### Weather Island — Roofs and underside

`66063c7f-ee2e-489a-944e-e5317edba537` · `island-weather.html` · goal 999 · 244 calls · 7 tool errors · 29 shell jobs · 41 image results

Reads 43–64 included another project’s core, main and water code. The first shell launch at 190 ran into script policy. Console output at 241 pointed at Lifeguard Hut. A stream stalled for 300 seconds at 744; eight image-offload requests followed in this run.

At 1014 the tester flagged inverted roofs, transparent sides and underside, plus a jagged water boundary. Result 1317 shows a later island view. Call 1329 selected the page by URL and checked camera motion and the switch to manual control. That is stronger targeting, but an underside capture is still the relevant acceptance test.

**Error mix:** `MCP_TOOL_ERROR` × 2, `MCP_TIMEOUT` × 2, `FS_NOT_FOUND` × 1, `PATCH_SYNTAX` × 1, `FS_PATCH_MISMATCH` × 1.

### Ship Engine Room — Design revision, not a failed brief

`744f36b1-4481-4b66-b958-1baee8b15588` · `ship-engine-room.html` · goal 764 · 165 calls · 7 tool errors · 20 shell jobs · 21 image results

Read shared source at 36–66. Edit 241 supplied unchanged text. Browser call 294 assumed require existed. At 678 a Python image comparison failed on an unavailable dependency. Retrying with a different interpreter at 690 produced an actual comparison: maximum channel difference 1, 79 nonzero pixels. The goal reviewer rejected its own response at 758; the retry at 763 led to completion at 764.

At 779 the tester asked for a more open model: remove the roof, window and ladder and equalise wall heights. The later images (882, 892) and state probes (876, 886) document the revision. Treat the change as an art-direction request. The earlier image comparison predates this revision.

**Error mix:** `MCP_TOOL_ERROR` × 4, `FS_EDIT_NOT_FOUND` × 1, `INVALID_ARGS` × 1, `AUTO_REVIEW_FAILED` × 1.

### Lifeguard Hut — Water leaking through the cut edge

`a50b2961-221d-4ca5-9c8c-2c33e11183ab` · `lifeguard-hut.html` · goal 844 · 185 calls · 7 tool errors · 21 shell jobs · 32 image results

Command 37 returned a directory listing before a substring error. Six patch errors followed, including mixed patch/edit fields at 342 and 389. The retries at 347 and 394 used two different tools and both returned cleanly.

At 858 the tester reported protruding water and requested better physics. Patches 881 and 891 missed context. The numerical check at 996 found no GL error, a small reported seam mean, and the same sampled height at 0, 8 and 16 seconds. Useful evidence of periodic motion, not proof of convincing physics or no overlap at every angle.

**Error mix:** `FS_PATCH_MISMATCH` × 4, `PATCH_SYNTAX` × 2, `MCP_TIMEOUT` × 1.

### Flying Boat Picnic — The first water repair did not settle it

`70dcdf42-f536-4497-b35c-58aa872c6fa0` · `flying-boat-picnic.html` · goal 488 · 141 calls · 6 tool errors · 30 shell jobs · 28 image results

At 153 an exception pointed to Lifeguard Hut. A missing screenshot at 345 also broke a check. These should not be reported as defects in the flying boat.

The first request (502) covered tree placement, water depth and flight height. At 683 the tester still saw a flat surface. At 685 a zero exit hid a missing helper file. Probe 727 later counted 240 top and 240 bottom wall points; 740 sampled three views and 755 exercised pause/orbit. Matching counts improve the case for constructed sides but do not verify every seam.

**Error mix:** `MCP_TOOL_ERROR` × 4, `FS_NOT_FOUND` × 1, `MCP_TIMEOUT` × 1.

### Clapwater Bastion — Flat sea seen from the side

`63a26b32-e42c-4db0-8156-997beeec4723` · `clapwater-bastion.html` · goal 763 · 159 calls · 6 tool errors · 28 shell jobs · 22 image results

The run read the shared build script (34) and core/style (64–65). A browser target disappeared at 413 and a replacement string did not match at 443.

At 778 the tester described a top texture without sides. The response changed the water to a volume. The final rebuild (840) and probe (847) returned moving edge heights spanning −0.143 to 0.138 and a bed corner at −1.735. Captures 854–855 show the revised cutaway. This is a good example of measuring the part named in the feedback.

**Error mix:** `MCP_TOOL_ERROR` × 3, `MCP_TIMEOUT` × 2, `FS_EDIT_NOT_FOUND` × 1.

### Clover — Moving foliage at the boundary

`7405ec4a-1a59-4d4f-ac69-f526f8f79c6e` · `clover-amphitheatre.html` · goal 783 · 151 calls · 12 tool errors · 34 shell jobs · 15 image results

Browser calls 257, 277 and 365 show lost context or invalid page state. Both malformed patches (333, 533) were followed by direct edits (338, 538).

At 798 the tester identified clovers swaying through the side of the land. The response moved planting inward. Calls 845 and 855 used fresh browser contexts; results 851 and 861 record new views. Check the extremes of sway rather than judging a single pose.

**Error mix:** `MCP_TOOL_ERROR` × 4, `MCP_TIMEOUT` × 4, `FS_PATCH_MISMATCH` × 2, `PATCH_SYNTAX` × 2.

### Rain Bells — Rain coverage and glare

`68aac2a7-387f-478c-b950-c76c00fdb39f` · `rain-bells-of-the-hill-school.html` · goal 653 · 161 calls · 12 tool errors · 23 shell jobs · 20 image results

The run read two existing build scripts (32–33). Call 166 hit navigation trouble; 378 lost a page. A malformed patch at 486 was followed by another patch at 491. The static inspection command at 623 exited 1 without useful output; that alone does not identify a scene bug.

At 668 the tester wanted rain across the whole shot and less reflection. Calls 865 and 875 sampled rain intensity, spout, cup and wave state over time. These establish changing state. A fixed-camera comparison at heavy rain is needed to judge the apparent footprint.

**Error mix:** `MCP_TOOL_ERROR` × 6, `MCP_TIMEOUT` × 5, `PATCH_SYNTAX` × 1.

### Beach under the Glacier — Repeated shoreline regression

`afeb4c92-1620-41ba-b0fa-baf37913a28a` · `beach-under-the-glacier.html` · goal 1343 · 355 calls · 20 tool errors · 96 shell jobs · 40 image results

This was the largest run by calls and message-token volume. Six shell failures were Node diagnostic scripts (529, 615, 627, 639, 685, 697), not six observed crashes of the scene. Thirteen browser timeouts had the specific MCP_TIMEOUT code.

The tester reported missing water, a stepped glacier and spikes (1358), then persistent spikes (1660). At 1865 the fix was reported worse: exposed sand and distorted reflections. At 1973 the tester proposed extending the water under the shore. Calls 1976–1986 changed geometry and simulation; images 2004 and 2009 precede a final edit at 2013. The rebuild and runtime probe at 2018 and 2025 returned no page errors, but no later user approval confirms that the spikes disappeared.

**Error mix:** `MCP_TIMEOUT` × 13, `MCP_TOOL_ERROR` × 6, `FS_PATCH_MISMATCH` × 1.

### Ceiba’s Blue Window — Underwater gaps after many checks

`6592a962-563b-4d5a-a124-61411e384f36` · `ceibas-blue-window.html` · goal 1195 · 303 calls · 5 tool errors · 24 shell jobs · 53 image results

This run read Weather Island modules (43–62), including the water file at 44. It recorded 12 requests to offload images. The present call at 1203 came after goal completion but before the first user revision.

At 1216 the tester reported separated surfaces and gaps. At 1474 the tester still saw holes and asked for removal of the underwater structure and a change in clarity. The later rebuild (1585) and wind/wave check (1592) showed a response to wind. That does not measure whether the geometry is watertight. The two issues need different tests.

**Error mix:** `MCP_TIMEOUT` × 3, `MCP_TOOL_ERROR` × 2.

### Chestnut — Root placement and mixed console evidence

`cbaac466-cada-4118-a07a-d465c2b097ec` · `chestnut-switchbacks.html` · goal 811 · 171 calls · 10 tool errors · 29 shell jobs · 16 image results

Reads 88–89 included existing main and core code. At 174 the console pointed to the Glacier file, and at 204 to Ceiba. Do not charge the console message count to Chestnut. Direct edits at 229 and 504 failed to find their targets.

At 826 the tester saw roots that read as upside-down trees. Calls 908 and 918 used new contexts. The latter returned empty logs but a null state field. Images 914, 924 and 929 give better evidence of the placement change than that null field.

**Error mix:** `MCP_TIMEOUT` × 5, `MCP_TOOL_ERROR` × 3, `FS_EDIT_NOT_FOUND` × 2.

### Golden Hour Village — Local Maya case study

`a2e30432-5172-4e80-84de-6a615dccd43e` · `golden-hour-village.html` · goal 478 · 264 calls · 10 tool errors · 2 shell jobs · 33 image results

The local model used the same workspace but a different brief and dependency policy. Tool calls 35–36 checked Three.js. The JavaScript fetch at 147 was rejected by the tool. The saved HTML uses an allowed Three.js CDN import map. It is a single file, not a fully offline build.

The first goal closed at 478. Four user messages (493, 584, 848, 1137) covered three distinct instructions. See the local case study for the interruptions, the evolving brief, and the final route and collision checks.

**Error mix:** `MCP_TOOL_ERROR` × 7, `MCP_TIMEOUT` × 2, `WEB_UNSUPPORTED_CONTENT_TYPE` × 1.

## Interrupted attempts and test administration

- **Pagoda, ed47.** An early HTML attempt (51) preceded permission to download Three.js (56). Web download and content-type problems followed (58, 65); the library file was empty at the later check. The turn was aborted, then the goal was paused and cleared. It is not a separate successful project.
- **Weather Island, 23aa.** This second local session read existing modules (39–80), rebuilt a 787,247-byte HTML file (86), and started checking it. It was aborted and paused. It inherited the existing Weather build, so it cannot serve as a local generation benchmark. The hosted Weather attempt and this later local session shared a folder.
- **Croft.** A preliminary session (8671) stopped after six discovery calls. The tester then accidentally submitted the same goal twice (10fc, ef75). Both finished. All three used the [same objective](briefs/croft.txt). Kept for accounting only.

## Environment, scope and integrity

The Windows PC ran DeepSeek Harness and browser tools. The inventory captured during the audit was Windows 11 Pro 25H2 build 26200.10248, MACHINIST X99 PR9, Xeon E5-2650 v4 (12 cores, 24 threads), 2 × 16 GiB DDR4-2400, 512 GB NVMe, GTX 1060 6 GB (6,144 MiB; driver 582.78). Installed tools: Harness 0.4.0-alpha.2, PowerShell 7.7.1, Python 3.12.10, system Node 24.16.0, Harness Node 24.22.3, Playwright Chromium 159.0.8154.6, OpenSSH for Windows 9.5p2. This is an inventory, not a version history. Local inference ran on a separate Maya server. Hosted hardware is not established by these logs.

All 17 headers were v4, standard preset, in the same working directory. All 14 completed runs recorded `danger-full-access`. Weather, Ship and Lifeguard switched approval policy from `never` to `ask`. The workspace name does not certify data redaction. One route label was used for hosted replies. There is no separate OpenRouter comparison here.

The snapshot contains 16,364 JSONL rows including headers, 44,049,358 decompressed bytes, 2,880 assistant messages, 1,711 recorded reasoning blocks, 2,956 issued calls, 442 shell jobs and 407 distinct referenced images. The private export includes the original compressed streams and decoded records. This analysis does not infer anything the logger did not store. The repository contains only selected browser views, original project objectives and derived data, not the private conversations or raw reasoning.

**Validation exception:** the standard verifier stopped on the Village result pairing. The original log has 2,958 result rows for 2,956 calls. At 865 and 867, compaction explicitly shadowed results 502 and 522. Rows 866 and 868 reused the call IDs from reads 501 and 521. The audit preserved all rows, counted the first result per call, and verified the two shadow links separately. A second pass checked header IDs, continuous event sequences, JSON arguments, one original result for each issued call, job IDs and settlement, and SHA-256 digests. No unmatched original calls remained. The standard checker itself was not changed or marked as passed.

**Reproduction.** Join on session key and sequence, never on sequence alone. The project index maps keys to UUIDs. `early-reads.csv` counts successful `read` calls before the first `write`, `edit` or `apply_patch` call, not every possible input. For overlap, split the second script into lines, discard trimmed lines shorter than 28 characters and lines starting with `//`, `/*` or `*`, collapse whitespace and compare case-sensitively. Count distinct exact matches and the longest continuous block in filtered order with automatic junk filtering off. Code similarities reflect common libraries, instructions and patterns as well as possible reuse. They do not identify intent.
