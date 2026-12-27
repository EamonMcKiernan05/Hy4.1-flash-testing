# HY4.1 Flash in DeepSeek Harness: what I found when I moved the camera

The sea around Clapwater Bastion looked fine from above. I dropped the camera to the side and I could see straight through the gap between the waves and the seabed. HY4.1 Flash had built the surface of the sea and left the sides out. Its tools had already returned 17 images, and DeepSeek Harness had marked the goal complete.

That gap is the thing I kept running into across **12 interactive browser scenes**. The model could build a detailed scene, open it in a browser and run quite specific checks. What it often missed was the question I actually needed the check to answer. Does the water join the land? Can a person walk across the bridge? Do the leaves stay inside the model when the wind picks up?

I got some really good results by talking through what looked wrong, pointing at the exact part of the scene and asking for another pass. I was particularly happy with the [local build of Golden Hour Village](#golden-hour-village-on-local-maya-l). I still had to ask for changes on every project. Some of those were fixes. Others were changes I decided I wanted once I saw the result.

![Selected browser captures from the twelve projects, with project codes and event numbers](figures/scenes.jpg)

*I chose one view per project from the images the tools returned. These are working views, not necessarily the last version of each file. The gold code and number under each picture identify its [source event](data/figures.csv).*

[Method](#what-i-counted) · [Revisions](#how-much-work-came-after-the-first-build) · [Water](#why-the-water-kept-going-wrong) · [Local model](#golden-hour-village-on-local-maya-l) · [Tool errors](#where-the-tools-failed) · [Reuse](#what-the-model-reused) · [Tokens](#what-the-token-counts-mean) · [All 12 projects](#project-notes) · [Checks](#how-i-checked-the-records)

## What I counted

I used a fresh DeepSeek Harness (DSH) workspace for this batch. “Sanitised” was my folder label, not a different version of HY4.1 Flash. I left out all eight Blender sessions. That left 17 browser sessions from 25 workspace entries. I matched the original `/goal` text across those 17 sessions and found 13 distinct briefs.

I made a mistake with Croft. I sent the same goal to two sessions. Both finished, so I excluded both rather than pick whichever looked better. I also kept three interrupted starts out of the project results. I could account for all 14 completed sessions and their 14 distinct HTML files, but only **12 projects** belong in this review. The [excluded sessions](#what-i-left-out) stay in the data so the totals can be checked.

For the 11 hosted projects, Harness recorded the model ID `hy4-flash-dev-1215` in the [session inventory](data/sessions.csv). I ran Golden Hour Village locally with Maya-L. They had different briefs. I didn’t run the same scene under controlled conditions at different precisions, so I can describe the local result but I can’t put a number on quality lost to quantisation.

I treated three things separately:

1. **Delivery.** Did DSH record an explicit goal completion, and was the HTML file present?
2. **Execution.** Did a tool return a result? Did the command it launched actually succeed?
3. **Visual quality.** Did the change address the problem I reported? Where I only have a console check or a different camera angle, I say so.

The logs for the 12 projects contain 2,481 assistant messages and 1,453 recorded reasoning blocks. I counted 2,542 issued tool calls. A single assistant message can request several tools, or none. Of 210 records labelled `user/message`, only **20** were my direct follow-ups. Harness also puts reminders and other context under that label. I counted my original goals separately.

## How much work came after the first build?

I split the work at the end of the first turn. That first turn could already contain hundreds of steps, including edits, screenshots and retries. It wasn’t a single model response. The links below open the exact briefs. “Errors” counts structured tool failures across all turns. “Images” counts tool image results **before** the first goal-complete marker. “Replies” counts my follow-ups.

| Project | ID | First calls | Later calls | Errors | Images | Replies | Output tokens |
|:--|:--|--:|--:|--:|--:|--:|--:|
| [Pagoda](briefs/sky-temple.txt) | P01 | 169 | 74 | 12 | 15 | 1 | 156,227 |
| [Weather Island](briefs/island-weather.txt) | P02 | 185 | 59 | 7 | 35 | 1 | 167,869 |
| [Ship Engine Room](briefs/ship-engine-room.txt) | P03 | 142 | 23 | 7 | 18 | 1 | 142,698 |
| [Lifeguard Hut](briefs/lifeguard-hut.txt) | P04 | 155 | 30 | 7 | 25 | 1 | 145,800 |
| [Flying Boat Picnic](briefs/flying-boat-picnic.txt) | P05 | 92 | 49 | 6 | 19 | 2 | 130,572 |
| [Clapwater Bastion](briefs/clapwater-bastion.txt) | P06 | 142 | 17 | 6 | 17 | 1 | 110,710 |
| [Clover](briefs/clover-amphitheatre.txt) | P07 | 139 | 12 | 12 | 12 | 1 | 116,049 |
| [Rain Bells](briefs/rain-bells-of-the-hill-school.txt) | P08 | 121 | 40 | 12 | 15 | 1 | 123,823 |
| [Beach under the Glacier](briefs/beach-under-the-glacier.txt) | P09 | 238 | 117 | 20 | 16 | 4 | 212,563 |
| [Ceiba’s Blue Window](briefs/ceibas-blue-window.txt) | P10 | 235 | 68 | 5 | 42 | 2 | 169,442 |
| [Chestnut](briefs/chestnut-switchbacks.txt) | P11 | 151 | 20 | 10 | 11 | 1 | 114,067 |
| [Golden Hour Village](briefs/golden-hour-village.txt) | P12 | 93 | 171 | 10 | 11 | 4 | 171,366 |
| **All projects** | | **1,862** | **680** | **114** | **236** | **20** | **1,761,186** |

*Why the image counts differ:* I counted **236** tool images before goal completion in this table. The [project notes](#project-notes) cover **352** tool images across all turns, including those 236. For example, Clapwater had 17 before completion and 22 overall. Neither count includes the 21 images I attached. Both columns are in [revisions.csv](data/revisions.csv).

![Stacked bar chart of first and later tool calls for each build](figures/turn-calls.png)

*Gold is the first turn. Slate blue is later turns. The numbers on the right are first calls + later calls, taken from [revisions.csv](data/revisions.csv).*

**More than a quarter of all calls came after the initial turn.** That figure includes retries, recovery and new requests as well as bug fixes. The local village contributed 171 of those 680 calls. Even without it, the hosted sessions used 509 of 2,278 calls on later turns (22.3%). The median hosted build used 171 calls in total.

The tools returned between 11 and 42 images per project before goal completion. I still spotted gaps in Ceiba’s Blue Window after 42. An image result tells me what was available to the model, not what it noticed. I attached another 21 images across the hosted sessions to show what I meant.

There are two reasonable ways to count follow-up work. If I split on the goal marker instead, I get 681 calls after completion. The extra one is Ceiba’s `present` call at event 1203. The goal had closed at 1195, but I hadn’t asked for a change yet. That’s why I use 680 for the chart. [Turn breakdown](data/revisions.csv) · [Goal breakdown](data/phases.csv) · [My feedback](data/feedback.csv)

## Why the water kept going wrong

In six of the 11 hosted projects I raised a problem with water depth, gaps, edges or missing sides: Weather Island, Lifeguard Hut, Flying Boat Picnic, Clapwater Bastion, Beach under the Glacier and Ceiba’s Blue Window. I counted each project once. I didn’t include the glare in Rain Bells or my request to change the river route in the village.

Eight of the 12 briefs explicitly asked for “a connected top, volumetric sides and a finished back”. That describes the whole model. In the water scenes, the difference between a surface and a solid volume was easy to spot once I lowered the camera.

![Two views of Clapwater showing the exposed gap and the new water sides, then two Glacier shoreline views with different reflection distortion](figures/water-edges.jpg)

*Top: look along the right edge of the base. Bottom: look at the dark bands below the ice. I’ve used actual tool captures. The waves are at different points in their cycle.*

### Clapwater: a fix I could see and measure

The top-left capture (P06, 752) already shows the gap. I pointed it out at 778. At 791 the model built sides around the perimeter, matching the resolution of the moving surface. The vertex shader, which positions the points of the mesh, used `mix(h, aBed, aSide)` to place each point between wave height and bed height. That let the upper rim move with the waves while the lower rim stayed on the bed.

It adjusted the shading at 835 and rebuilt the file. The check at 847 measured edge heights from −0.143 to 0.138 with a bed corner at −1.735 in scene units. At 854 I could see blue sides filling the gap. I found the combination useful: the picture showed the change and the numbers explained why the top edge could follow the waves.

### Glacier: a change that made things worse

Beach under the Glacier took 355 calls, more than any other project. I sent four messages and nine images. I pointed out missing water and spikes at 1358. The spikes were still there at 1660. At 1865 I said the change had made it worse. More sand showed through and the reflections were distorted. At 1973 I suggested extending the water under the sand.

One change at 1976 moved the shader’s cut-off from `if (depth < 0.012) discard;` to `if (depth < -0.45) discard;`. That let the water extend further into the bank before the shader stopped drawing it. The model also changed the foam and opacity, so I can’t attribute the whole difference to one line.

The distortion is less obvious in capture 2004 than in 1827. But the waves moved, and another edit followed at 2013. The final check at 2025 found no page errors. I didn’t confirm that the spikes had gone. I’d want a fixed view of the same shoreline through a complete wave cycle before calling that fixed.

### The same problem away from water

A clover leaf can start inside the edge of the land and swing straight through it. A villager can stand correctly on the road and then walk through a stall. The model was much better at checking these problems once I described the movement and the boundary together. In Ceiba, a test showing that waves responded to wind still didn’t answer my question about holes under the surface.

I also changed my mind about the Ship Engine Room. I wanted the roof, window and ladder removed so I could see inside. I’ve counted the work, but I wouldn’t call that a failure to follow the original brief.

## Golden Hour Village on local Maya-L

I thought the local quantised model held up really well on this one. The warm light coming through the windows, the stalls around the well and the river winding past the church made it feel like a place. I liked the result a lot more after the revisions. It took repeated prompts, and I had to be quite specific about what needed fixing.

![Six views from Golden Hour Village, from the first river and dusk views to the market, bridge and revised river](figures/village.jpg)

*The first two views are from the initial turn. The others show the revised river, plaza and bridge. I used screenshots to guide my feedback across the builds. The village log itself has 33 tool images and four direct text messages, with no image attached to those four messages.*

### What I ran

I checked which pack actually served the requests. DSH switched from the hosted selection to `maya` before the first request. All 250 assistant messages in this session used `maya / hy4.1-flash`. The [matched request rows](data/maya.csv) identify **Hy4.1-Flash-Maya-L** on both sides of a restart. The private engine startup log showed two GPUs and a 262,144-token context window.

I matched each of those 250 messages to a separate engine entry in order: 104 before the restart and 146 after. The prompt length, reused input, fresh input and generated count matched. I recorded the two additional summary requests separately in [compactions.csv](data/compactions.csv). They are not part of the 250. The first prompt used 16,652 input tokens with no reuse and generated 73 tokens. I’m using the pack name from those records. I didn’t inspect the weights independently.

### Getting people across the bridge

The first turn used 93 calls. The lighting and reflections were already there, but the river was too short, the church sat too low and some objects floated. I’d asked for villagers and a lake or river, not a bridge. The model added one, and a person walked through it. That last issue gave me a much more useful test than asking whether the village looked finished.

- **Events 493 and 584.** I sent the same detailed correction twice. The server stopped during the first correction turn. Two more turns ended in connection refusal. The 16 transport failures in the log weren’t 16 more instructions from me.
- **Event 848.** I wanted the paths to stop at the outer paved ring instead of running into the well. I also pointed out a house overlapping the church, a path going into the wheat and the shape of the river. The overhead and extended-river views at 1020 and 1111 show the response. Pedestrians still clipped through objects.
- **Event 1137.** I asked for clearance around the well, stalls, buildings, fences and other people. I also wanted longer paths, more trees and a wider field. The model then checked where the walkers actually went.

At 1304 the movement check reported minimum clearances of 1.05 scene units from obstacles, 3.35 from fences and 0.92 from other walkers. It flagged no low-terrain samples. At 1359 the walker and the bridge deck both had a height of **0.66**, with the water at **−0.95**. That’s the check I wanted: is the person on the deck where they cross the river?

Those were samples from the build’s own checks, not proof that every route was clear. The model made a later edit to the day and dusk controls at 1414. It reloaded at 1419, found no logged warnings or errors at 1424 and reported a ready state at 1429.

| Turn | Outcome | Calls | Fresh input | Cache reads | Output |
|--:|:--|--:|--:|--:|--:|
| 1 | First delivery | 93 | 128,349 | 8,714,860 | 82,396 |
| 2 | Server stopped | 16 | 38,568 | 2,520,241 | 23,466 |
| 3 | Connection refused | 0 | 0 | 0 | 0 |
| 4 | Connection refused | 0 | 0 | 0 | 0 |
| 5 | Resumed and completed | 40 | 220,201 | 7,730,473 | 14,518 |
| 6 | Layout revision | 56 | 115,299 | 5,348,218 | 21,463 |
| 7 | Movement and detail revision | 59 | 107,160 | 4,855,979 | 29,523 |

Zero means no recorded assistant usage in that turn. The table excludes separate summaries. [All turn records](data/turns.csv)

The village was the only project where later turns used more tools than the first: **171 of 264 calls (64.8%)**. They accounted for 70.2% of its recorded request volume, excluding summaries. Some of that was recovery from the restart. I wouldn’t use those figures to argue that quantisation caused the extra work.

My takeaway is that I could get a really good result out of this local model if I gave it enough detail and didn’t expect a perfect first go. Asking for the paths to end at the edge of the paved ring gave it a boundary it could implement. A general request to improve the village wouldn’t have told it which part I cared about.

## Where the tools failed

### Most tool errors came from browser checks

I counted **114 structured errors in 2,542 calls (4.5%)**. Browser tools accounted for 87 of them (76.3%), despite being 674 of the calls. The 11 hosted projects contributed 104 errors across 2,278 calls. Village had 10 across 264. I wouldn’t use the error rate as a model accuracy score. A browser timeout, a malformed edit and a defect in the generated page are different things.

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

- **Timeouts:** 38 browser errors had code `MCP_TIMEOUT`. Another 22 of 49 `MCP_TOOL_ERROR` results contained timeout wording. The remaining 27 had neither of those indicators. A timeout does not prove the page operation never ran.
- **Wrong execution context:** both Pagoda (636) and Ship (294) tried `require` where it was not defined. Village (750) tried to access `villagers` without a visible binding. Some checks failed before they could test the scene.
- **Recovery:** after 87 browser errors, the next issued call used a different tool 34 times, changed arguments on the same tool 48 times and repeated the tool and arguments exactly 5 times. The next call returned without a structured error 74 times. This measures a change of approach or a clean call, not a confirmed fix. Only calls issued after the error result count.

### Patch formatting is a repeatable model-side miss

All six `PATCH_SYNTAX` errors combined a patch input with `old_string` and `new_string` fields from the direct edit interface. They occurred in Weather Island, Lifeguard, Clover and Rain Bells. Three immediate retries used a corrected patch and three switched to `edit`; none of those next calls returned a structured error. The JSON itself parsed in every case. This is a tool-format issue, not a broken JSON stream.

**Patches with more separate changes failed to match more often.** Excluding syntax errors, the context mismatch counts were 3/154 for one or two `@@` markers (1.9%), 3/65 for three to five (4.6%) and 5/27 for six or more (18.5%). Eight zero-marker attempts had no mismatch. Larger patches may also be harder tasks; the data do not prove causation. After the 11 mismatches, the next action was read/search six times, patch four times and direct edit once. I’d ask it to reread the target and split the patch when several regions have moved.

### Why I checked the command exit codes

All 385 main PowerShell launches returned without a structured tool error. **14 commands exited 1.** Six were Glacier diagnostic scripts, three Pagoda inspections, and one each in Weather Island, Ship, Lifeguard, Rain Bells and Chestnut. Pagoda 169 actually produced the HTML before its inspection failed. Rain Bells 623 returned no useful explanation. Three zero-exit jobs still emitted meaningful error text: Flying Boat 685 and Glacier 1570/1706. The latter were failed image crops. These are separate observations, not 17 broken builds.

I saw useful persistence too. Ship changed Python runtime when an image comparison failed. Clapwater checked edge movement against the seabed. Flying Boat eventually counted top and bottom side vertices. These are better tests than relying on a blank console, provided they address the original complaint.

## What the model reused

I kept builds from other vendors’ models in separate workspaces. I checked whether HY4.1 Flash had opened one of those builds instead of starting its own. **I found no explicit command to read, import or copy a project from those other workspaces.** I did find reuse inside this one. I could inspect the recorded calls, not every file the operating system opened. I checked names and parent paths in normalised arguments, including shell and browser code. Dynamically constructed paths cannot be ruled out.

1. **Shared starting files.** Ten of the 11 hosted runs read `build.ps1` before the first recorded write/edit/patch. Eight also read existing source files. Weather Island read core and water code at 48–64. Ceiba later read Weather Island’s own water module at 44. A shell could also write files, so this is a defined indicator, not a complete reconstruction of the filesystem.
2. **Shared code in saved outputs.** The 11 hosted HTML files have a byte-identical 669,657-byte first script containing the Three.js licence. That library is not evidence of solution copying. I compared the second scripts across all [66 pairs](data/overlap.csv). **Pagoda and Weather Island** shared the most distinct lines after filtering: 209. Their longest continuous match was 10 lines. **Weather Island and Ceiba** shared 163 distinct lines but had the longest continuous match: 14 lines, starting in the camera projection code. The first measure counts matches anywhere; the second looks for them in the same order without gaps. I see evidence of common setup code, not enough to claim that one whole scene was copied.
3. **Shared browser.** Flying Boat 153 and Weather Island 241 showed Lifeguard stack traces. Chestnut 174 pointed at Glacier and 204 at Ceiba. An exception in another tab is not evidence that the current project threw it, or that its code was copied. Later checks often targeted pages by URL or opened new contexts. Separate browser profiles would make this much easier to audit.
4. **Literal folder rule.** The briefs prohibited looking outside the workspace. Seven hosted sessions successfully read images in the Harness browser-output directory outside it. Ship 690 also used an external Python runtime. These are not competing project builds, but the literal file boundary was not airtight. Calling the workspace “sanitised” didn’t isolate the files or the browser.

If I repeated this test, I’d start each attempt in its own empty folder with only the permitted libraries. I’d give it its own browser context and keep a copy of the first HTML file before asking for changes. A log can tell me that a particular edit ran. A final file hash can’t tell me exactly what the first version contained.

## What the token counts mean

The 12 builds generated **1,761,186 output tokens** in their recorded assistant messages. The much larger total below counts input read again on later requests. I separated the fresh input from those cache reads so I wouldn’t mistake 425 million tokens of request volume for 425 million tokens of new writing.

### Where the revisions used tokens

| Measure | First turns | Later turns | Later share |
|:--|--:|--:|--:|
| Tool calls | 1,862 | 680 | 26.8% |
| Structured errors | 90 | 24 | 21.1% |
| Fresh input | 3,583,276 | 3,102,729 | 46.4% |
| Cache reads | 255,591,532 | 161,238,271 | 38.7% |
| Output | 1,391,388 | 369,798 | 21.0% |
| Request volume, including cache reads | 260,566,196 | 164,710,798 | 38.7% |

The later turns accounted for **21.0% of output but 46.4% of fresh input**. A short message about a broken bridge can send the agent back to the source code, the browser and the image tools. The words I typed are only part of what it reads. The effect was still visible without the local run: the hosted revisions accounted for 17.7% of hosted output and 43.1% of fresh input.

### Reconciling the records

I checked all 2,879 assistant messages with usage fields across the full export. In each case, `total = fresh input + cache reads + output`. I counted an omitted cache-read component as zero on otherwise measured rows. The main row combines the hosted and village rows. The final row adds the two excluded groups to that main row.

| Set | Fresh input | Cache reads | Output | Total |
|---|---|---|---|---|
| Hosted main • 11 | 6,076,428 | 387,660,032 | 1,589,820 | 395,326,280 |
| Village • 1 | 609,577 | 29,169,771 | 171,366 | 29,950,714 |
| Main • 12 | 6,686,005 | 416,829,803 | 1,761,186 | 425,276,994 |
| Croft pair • excluded | 525,037 | 61,518,848 | 265,715 | 62,309,600 |
| Interrupted • excluded | 151,217 | 1,291,068 | 34,633 | 1,476,918 |
| All exported • 17 | 7,362,259 | 479,639,719 | 2,061,534 | 489,063,512 |

Cache reads were 98.4% of main-set input volume. I kept the local counts separate from hosted usage. They aren’t purchased tokens. A bill would also need the provider’s actual rates and cache policy.

- **Context limits.** Only the village recorded two context-window exceptions (864, 1201). Harness compacted the context, meaning it summarised earlier work for subsequent requests. The two separate summary events (870, 1203) add 227,272 fresh input, 135,391 reused and 6,774 generated tokens. **Including summaries: Village 30,320,151; main 425,646,431; exported 489,432,949** reported tokens. One interrupted Weather message (X02, event 119) had no usage. Missing is not measured zero.
- **Attempts.** The archive contains 44 attempt records. Hosted runs account for 22 image-offload requests (Weather 8, Ceiba 12, Flying Boat 2) and the Weather idle timeout. Village has 16 transport errors, one server-stop error and the two context exceptions. Two interrupted attempts had empty streams. These are separate from tool results. No nonzero usage was found in the attempt stream usage entries. I didn’t add streamed copies of final usage a second time.

## Project notes

I use the same project codes in the tables, images and notes. Each event number refers to that project only. A tool number points to the request; [calls.csv](data/calls.csv) gives the corresponding result and job reference. These notes reconstruct the checks from the sessions. They aren’t a separate play-through of every scene.

### Pagoda - Roof construction

`P01` · `sky-temple.html` · goal 949 · 243 calls · 12 tool errors · 49 shell jobs · 31 image results

The earlier attempt stopped during dependency setup. Here, patch 125 targeted a file that did not exist yet. Command 169 built the HTML, then failed while checking a substring. Browser probes 636 and 641 assumed Node features the browser did not provide.

At 964 I flagged the small huts, not the main pagoda. The agent rebuilt the roofs, saved detail views (1325; results 1331–1341) and exercised sound activation at 1350. The audio check is evidence of interaction, not roof geometry. I’d check the smaller buildings at the same zoom as the pagoda.

**Error mix:** `MCP_TOOL_ERROR` × 8, `FS_PATCH_MISMATCH` × 3, `FS_NOT_FOUND` × 1.

### Weather Island - Roofs and underside

`P02` · `island-weather.html` · goal 999 · 244 calls · 7 tool errors · 29 shell jobs · 41 image results

Reads 43–64 included another project’s core, main and water code. The first shell launch at 190 ran into script policy. Console output at 241 pointed at Lifeguard Hut. The model stream stalled at 744; eight image-offload requests followed in this run.

At 1014 I flagged inverted roofs, transparent sides and underside, plus a jagged water boundary. Result 1317 shows a later island view. Call 1329 selected the page by URL and checked camera motion and the switch to manual control. That is stronger targeting, but an underside capture is still the relevant acceptance test.

**Error mix:** `MCP_TOOL_ERROR` × 2, `MCP_TIMEOUT` × 2, `FS_NOT_FOUND` × 1, `PATCH_SYNTAX` × 1, `FS_PATCH_MISMATCH` × 1.

### Ship Engine Room - Design revision, not a failed brief

`P03` · `ship-engine-room.html` · goal 764 · 165 calls · 7 tool errors · 20 shell jobs · 21 image results

The model read shared source at 36–66. Edit 241 supplied unchanged text. Browser call 294 assumed `require` existed. At 678 a Python image comparison failed on an unavailable dependency. Retrying with a different interpreter at 690 produced an actual comparison: maximum channel difference 1, 79 nonzero pixels. The automatic goal review failed at 758; the retry at 763 led to completion at 764.

At 779 I asked for a more open model: remove the roof, window and ladder and equalise wall heights. The later images (882, 892) and state probes (876, 886) document the revision. I count that as a design change. The earlier image comparison predates this revision.

**Error mix:** `MCP_TOOL_ERROR` × 4, `FS_EDIT_NOT_FOUND` × 1, `INVALID_ARGS` × 1, `AUTO_REVIEW_FAILED` × 1.

### Lifeguard Hut - Water leaking through the cut edge

`P04` · `lifeguard-hut.html` · goal 844 · 185 calls · 7 tool errors · 21 shell jobs · 32 image results

Command 37 returned a directory listing before a substring error. Six patch errors followed, including mixed patch/edit fields at 342 and 389. The retries at 347 and 394 used two different tools and both returned cleanly.

At 858 I reported protruding water and requested better physics. Patches 881 and 891 missed context. The numerical check at 996 found no GL error, a small reported seam mean, and the same height at three points in the animation. Useful evidence of periodic motion, not proof of convincing physics or no overlap at every angle.

**Error mix:** `FS_PATCH_MISMATCH` × 4, `PATCH_SYNTAX` × 2, `MCP_TIMEOUT` × 1.

### Flying Boat Picnic - The first water repair did not settle it

`P05` · `flying-boat-picnic.html` · goal 488 · 141 calls · 6 tool errors · 30 shell jobs · 28 image results

At 153 an exception pointed to Lifeguard Hut. A missing screenshot at 345 also broke a check. These should not be reported as defects in the flying boat.

My first request (502) covered tree placement, water depth and flight height. At 683 I still saw a flat surface. At 685 a zero exit hid a missing helper file. Probe 727 later counted 240 top and 240 bottom wall points; 740 sampled three views and 755 exercised pause/orbit. Matching counts improve the case for constructed sides but do not verify every seam.

**Error mix:** `MCP_TOOL_ERROR` × 4, `FS_NOT_FOUND` × 1, `MCP_TIMEOUT` × 1.

### Clapwater Bastion - Flat sea seen from the side

`P06` · `clapwater-bastion.html` · goal 763 · 159 calls · 6 tool errors · 28 shell jobs · 22 image results

The run read the shared build script (34) and core/style (64–65). A browser target disappeared at 413 and a replacement string did not match at 443.

At 778 I described a top texture without sides. The response changed the water to a volume. The final rebuild (840) and probe (847) returned moving edge heights spanning −0.143 to 0.138 and a bed corner at −1.735. Captures 854–855 show the revised cutaway. This is a good example of measuring the part named in the feedback.

**Error mix:** `MCP_TOOL_ERROR` × 3, `MCP_TIMEOUT` × 2, `FS_EDIT_NOT_FOUND` × 1.

### Clover - Moving foliage at the boundary

`P07` · `clover-amphitheatre.html` · goal 783 · 151 calls · 12 tool errors · 34 shell jobs · 15 image results

Browser calls 257, 277 and 365 show lost context or invalid page state. Both malformed patches (333, 533) were followed by direct edits (338, 538).

At 798 I identified clovers swaying through the side of the land. The response moved planting inward. Calls 845 and 855 used fresh browser contexts; results 851 and 861 record new views. I’d check the extremes of sway rather than judge a single pose.

**Error mix:** `MCP_TOOL_ERROR` × 4, `MCP_TIMEOUT` × 4, `FS_PATCH_MISMATCH` × 2, `PATCH_SYNTAX` × 2.

### Rain Bells - Rain coverage and glare

`P08` · `rain-bells-of-the-hill-school.html` · goal 653 · 161 calls · 12 tool errors · 23 shell jobs · 20 image results

The run read two existing build scripts (32–33). Call 166 hit navigation trouble; 378 lost a page. A malformed patch at 486 was followed by another patch at 491. The static inspection command at 623 exited 1 without useful output; that alone does not identify a scene bug.

At 668 I wanted rain across the whole shot and less reflection. Calls 865 and 875 sampled rain intensity, spout, cup and wave state across the cycle. These establish changing state. A fixed-camera comparison at heavy rain is needed to judge the apparent footprint.

**Error mix:** `MCP_TOOL_ERROR` × 6, `MCP_TIMEOUT` × 5, `PATCH_SYNTAX` × 1.

### Beach under the Glacier - Repeated shoreline regression

`P09` · `beach-under-the-glacier.html` · goal 1343 · 355 calls · 20 tool errors · 96 shell jobs · 40 image results

This was the largest run by calls and request volume. Six shell failures were Node diagnostic scripts (529, 615, 627, 639, 685, 697), not six observed crashes of the scene. Thirteen browser timeouts had the specific MCP_TIMEOUT code.

I reported missing water, a stepped glacier and spikes (1358), then persistent spikes (1660). At 1865 I said the change made it worse: it exposed sand and distorted reflections. At 1973 I proposed extending the water under the shore. Calls 1976–1986 changed geometry and simulation; images 2004 and 2009 precede a final edit at 2013. The rebuild and runtime probe at 2018 and 2025 returned no page errors, but I didn’t confirm that the spikes had disappeared.

**Error mix:** `MCP_TIMEOUT` × 13, `MCP_TOOL_ERROR` × 6, `FS_PATCH_MISMATCH` × 1.

### Ceiba’s Blue Window - Underwater gaps after many checks

`P10` · `ceibas-blue-window.html` · goal 1195 · 303 calls · 5 tool errors · 24 shell jobs · 53 image results

This run read Weather Island modules (43–62), including the water file at 44. It recorded 12 requests to offload images. The `present` call at 1203 came after goal completion but before my first revision request.

At 1216 I reported separated surfaces and gaps. At 1474 I still saw holes and asked for removal of the underwater structure and a change in clarity. The later rebuild (1585) and wind/wave check (1592) showed a response to wind. That does not measure whether the geometry is watertight. The two issues need different tests.

**Error mix:** `MCP_TIMEOUT` × 3, `MCP_TOOL_ERROR` × 2.

### Chestnut - Root placement and mixed console evidence

`P11` · `chestnut-switchbacks.html` · goal 811 · 171 calls · 10 tool errors · 29 shell jobs · 16 image results

Reads 88–89 included existing main and core code. At 174 the console pointed to the Glacier file, and at 204 to Ceiba. I didn’t attribute those messages to Chestnut. Direct edits at 229 and 504 failed to find their targets.

At 826 I saw roots that read as upside-down trees. Calls 908 and 918 used new contexts. The latter returned empty logs but a null state field. Images 914, 924 and 929 give better evidence of the placement change than that null field.

**Error mix:** `MCP_TIMEOUT` × 5, `MCP_TOOL_ERROR` × 3, `FS_EDIT_NOT_FOUND` × 2.

### Golden Hour Village - Local Maya case study

`P12` · `golden-hour-village.html` · goal 478 · 264 calls · 10 tool errors · 2 shell jobs · 33 image results

The local model used the same workspace but a different brief and dependency policy. Tool calls 35–36 checked Three.js. The JavaScript fetch at 147 was rejected by the tool. The saved HTML uses an allowed Three.js CDN import map. It is a single file, not a fully offline build.

The first goal closed at 478. My four messages (493, 584, 848, 1137) covered three distinct instructions. See the [local case study](#golden-hour-village-on-local-maya-l) for the interruptions, the evolving brief, and the final route and collision checks.

**Error mix:** `MCP_TOOL_ERROR` × 7, `MCP_TIMEOUT` × 2, `WEB_UNSUPPORTED_CONTENT_TYPE` × 1.

## What I left out

- **Pagoda, X01.** An early HTML attempt (51) preceded permission to download Three.js (56). Web download and content-type problems followed (58, 65); the library file was empty at the later check. The turn was aborted, then the goal was paused and cleared. It is not a separate successful project.
- **Weather Island, X02.** This local attempt read existing modules (39–80), rebuilt a 787,247-byte HTML file (86), and started checking it. It was aborted and paused. It inherited the existing Weather build, so it cannot serve as a local generation benchmark. The hosted Weather attempt and this later local session shared a folder.
- **Croft, X03–X05.** The first attempt stopped after six discovery calls. I accidentally sent the [same brief](briefs/croft.txt) to two more sessions. Both finished. I kept the three records for the inventory only.

## How I checked the records

I used a Windows 11 Pro PC with a Xeon E5-2650 v4, 32 GiB of memory and a GTX 1060 with 6 GB of video memory for Harness and the browser. The software inventory included DeepSeek Harness 0.4.0-alpha.2, PowerShell 7.7.1, Python 3.12.10, Node 24.16.0, the Harness Node runtime 24.22.3 and Playwright Chromium 159. I ran local inference on a separate Maya server. The logs don’t identify the hosted hardware.

All 17 sessions used the v4 log format, the standard preset and the same working directory. All 14 completed sessions recorded `danger-full-access`. Weather Island, Ship Engine Room and Lifeguard Hut switched the approval policy from `never` to `ask`. Some runs overlapped. Those conditions matter when interpreting permission requests and browser errors.

### What readers can check

The [data guide](DATA.md) explains how to reproduce the counts. I included the patch sizes, a flag for mixed editing fields, a flag for reads from the browser’s image folder and the byte length of each first script. Those fields let readers check my totals without publishing private paths, source files or full tool arguments.

The tables don’t establish the hardware inventory, GPU count, context limit, permission presets or which runs overlapped. Those details come from my private environment inventory and logs. The event references show where checks ran. They don’t expose the raw result text, so observations such as the walker’s height are my account of those checks.

### Source coverage

I checked the hashes of all 17 decoded logs against the [archive manifest](data/archive.csv) and all 14 completed HTML snapshots against the [file inventory](data/artifacts.csv). The logs contain 16,364 rows including headers, 44,049,358 decompressed bytes, 2,880 assistant messages, 1,711 recorded reasoning blocks, 2,956 issued calls, 442 shell jobs and 407 distinct referenced images. The project figures above use only the 12 included sessions.

I kept the complete source logs private. The shared tables use project codes instead of original session identifiers. They contain counts and event references, not the conversations, model reasoning, tool arguments or raw results. I included the original project briefs and selected browser views so the reader can compare what I asked for with what I got.

### Why the result count is higher than the call count

The standard checker stopped at the village session. Across the archive I had 2,958 tool results for 2,956 calls. The extra two were copies after Harness summarised the conversation. Village events 865 and 867 explicitly referred back to results 502 and 522. Events 866 and 868 reused the call IDs from reads 501 and 521.

I preserved the events, verified the two links and counted only the first result for each issued call. A separate pass checked the headers, event sequence, JSON arguments, original result for each call, job settlement and file hashes. Every original call had a matching result. I haven’t treated the original checker as having passed.

### How I checked source overlap

I counted successful `read` calls before the first `write`, `edit` or `apply_patch` as [early reads](data/early-reads.csv). This misses files read through other tools. For each pair of projects, I compared the second script in each HTML snapshot, separate from the shared library. I removed lines shorter than 28 characters after trimming, skipped lines starting with `//`, `/*` or `*`, collapsed whitespace and kept case intact. I counted distinct exact matches and the longest continuous block in filtered order, with automatic junk filtering off. Shared lines can come from common instructions or routines. They can’t establish intent.

[Data guide and counting rules](DATA.md) · [All project briefs](briefs/) · [Derived tables](data/)

## What I would change in my next test

I’d keep the first delivery and give the model a short inspection list before I gave it my own feedback. For a cutaway, I’d ask for a low orbit and a view from underneath. For water, I’d keep the camera fixed on the join and watch a full wave cycle. For a walking route, I’d ask for the height of the deck under the walker and the clearance from the nearest obstacle.

That last check is why the village stands out for me. I liked the look of it, but the useful part of the exchange was getting from “someone walks through the bridge” to two numbers I could compare. I’d trust HY4.1 Flash to build the next scene. I’d still move the camera myself before I called it finished.
