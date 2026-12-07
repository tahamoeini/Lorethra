# Changelog

This file is the readable change history for Lorethra. Entries dated 2026-10-29 through 2026-11-05 record implementation commits and their integration; they remain historical after merge. Current acceptance status is in [PROJECT_STATUS.md](docs/PROJECT_STATUS.md) and [ACCEPTANCE_MATRIX.md](docs/ACCEPTANCE_MATRIX.md). The earlier section moves dated implementation notes that previously lived in the acceptance matrix; those dated entries are historical snapshots and do not describe current-source validation.

## 2026-12-06 — Clarify narrator choices and retry snapshots

- Story Studio now presents local Ollama and the signed-in Codex app-server as the primary narrator choices. Additional hosted APIs and local servers remain available under **More providers**; model selection, Codex reasoning, external-provider consent, and retry behavior remain in the existing settings flow.
- Provider discovery failures now direct the user to retry setup; **Set up narrator** focuses model choice when a provider is ready but has no selected model. Provider labels/help use at least 14px text and controls/disclosures target 44px.
- Story retries now reuse the saved public NPC snapshot and aliases from the original turn when that NPC remains accepted in the selected branch. Later edits cannot replace the original version; pending/rejected or future NPC profiles stay out.
- Fourteen focused memory-retrieval tests pass, including the historical NPC snapshot regression. The TypeScript/Vite build passes with a 591.57 kB main JavaScript chunk (155.82 kB gzip), above Vite's 500 kB advisory. Current-source browser, authenticated retry-route, keyboard/screen-reader, and live-provider acceptance remain open.

## 2026-12-07 — Measure local narrator profile smoke

- Refresh the read-only Ollama inventory to 23 tags. Run bounded local HTTP requests against `fast-qwen3.5:4b` and `general-qwen3.5:9b`, including short English and Persian writing samples; capture load time and generation speed, then confirm `ollama ps` is empty.
- The 4B samples produced 20.15–25.80 tokens/s; the completed 9B Persian sample produced 10.20 tokens/s. One default-thinking 4B request returned no visible text at an 80-token cap, and one 9B response hit a 96-token cap. These are diagnostic smokes only; no quality winner or default was selected. No tags, model files, or ComfyUI state were changed.

## 2026-12-07 — Harden story command parsing and reconcile media gates

- Extract teller-correction, image-command, and video-command parsing into a focused frontend module. Confirm `@teller fixthis`, `@teller fix this`, and `@teller fix` forms; reject unsupported image options such as `--cloud`; parse video first/last reference tokens and reject missing, duplicate, malformed, or unsupported leading options while keeping generation disabled.
- Update composer help to show the requested `@create-video` first/last syntax while stating video is disabled and unqueued. Update the project plan with the exact local Wan 2.1 FLF2V candidate, missing weights, partial license review, and remaining 4 GiB/runtime/recovery gates.
- `npm run test:story-commands` passes. `npm run build` passes with a 593.29 kB main JavaScript chunk (156.33 kB gzip), above Vite's 500 kB advisory. First/last values are syntax tokens only: there is no asset resolution, video queue, or output lifecycle. Current-source browser, live provider, image generation, and video runtime acceptance remain open.

## 2026-12-07 — Recheck local video graph blockers

- The live ComfyUI probe confirms the server is stopped and ComfyUI-Manager is absent; the workflow dependency mapper is unsupported. Static slot extraction returned 99 slots but marked them stale after the cached `/object_info` request received HTTP 403. A static graph check found missing exact model, CLIP Vision, RIFE/upscaler, and endpoint input files, plus incomplete node-version provenance. The user selected local-only and disabled; no node install, ComfyUI launch, model download, or workflow run was made.

## 2026-12-07 — Verify current story correction and platform suite

- Add an authenticated API regression proving a player correction reaches retry-provider input and the replacement remains on the adventure branch, with stale-revision rejection and idempotent replay.
- `npm run test:story-commands` passes; the focused API regression passes; the full Python unit suite passes 258 tests in 15.510 seconds on Python 3.13.16. `npm run build` passes with the 593.29 kB JavaScript advisory. No live provider or browser session was used.

## 2026-12-07 — Add fixed continuity matrix and refresh validation

- Add a six-case English, Persian, and mixed-script memory-retrieval fixture for NPC actions and locations, relationship changes, character identity, and corrected time. It asserts 6/6 expected memories at Recall@1 and checks future, proposed, actor-unauthorized, private, and superseded exclusions.
- The complete Python unit suite passes 259 tests in 14.136 seconds on Python 3.13.16; all 15 story-memory retrieval tests pass. This synthetic regression does not establish broad or human-judged continuity quality.
- Recheck browser-plugin availability: `@Browser` is still not exposed to the session; the plugin directory lists TinyFish as a separate, uninstalled integration. No Computer tool was used.

## 2026-12-07 — Verify reviewed-memory revision cutoffs

- Extend the continuity fixture with four historical cutoffs for one corrected bell-time memory: before review, after original acceptance, while the correction awaits review, and after correction acceptance. The old accepted value remains visible until the corrected value is reviewed.
- All 16 story-memory retrieval tests pass; the full Python suite passes 260 tests in 15.139 seconds on Python 3.13.16. Branch-wide and human-judged continuity evaluation remain open.

## 2026-12-07 — Verify branch-local memory history

- Extend the authenticated API regression to fork an adventure with two accepted memory versions, revise the child copy, and verify that the parent keeps its original history and revision. Mocked story-generation requests on each branch receive only that branch's current memory value.
- Correct both memory-history and visual-profile wrong-branch checks to change only the `branch_id` query parameter while keeping the same adventure ID. The prior substitutions changed both IDs and could pass with a 404 for the wrong adventure.
- Both focused API tests pass; the complete Python suite passes 260 tests in 15.233 seconds on Python 3.13.16.

## 2026-12-07 — Add contrastive continuity retrieval cases

- Expand the English, Persian, and mixed-script continuity fixture to 12 queries over 17 synthetic memories, adding close alternatives for actions, object locations, relationship timing, meeting place, identity details, and corrected time.
- All 16 story-memory retrieval tests pass; the full Python suite passes 260 tests in 14.645 seconds on Python 3.13.16. The fixed matrix returns 12/12 expected memories at Recall@1; broad human-judged quality remains unverified.

## 2026-12-07 — Expand contrastive continuity coverage

- Extend the synthetic English/Persian/mixed-script fixture to 16 queries over 25 memories, adding later-scene location, Persian object condition, reversed promise participants, and similar character appearance.
- The expected memory ranks first in 14/16 cases and within the top two in 16/16. The two top-one misses concern participant-role direction and a requested property whose value is absent from the query; including competing candidates does not prove a live narrator will resolve either correctly.
- All 16 focused memory-retrieval tests pass. Broad and human-judged continuity quality remains open.
- The full-suite rerun on this tree did not complete: it remained in `test_api_round_trip_preserves_adventure_and_excludes_private_manifests` for over 60 seconds and was interrupted without an assertion result. The earlier 260-test full-suite pass predates this fixture expansion.
- Browser plugin discovery still returns TinyFish as a separate, uninstalled integration; this session has no @Browser connection or connection action. No Computer tool was used.

## 2026-11-24 — Add StoryScene participants and provenance

- Preserve v1 scene history while adding the current v2 participant and interaction contract on SQLite schema v22. The canonical gateway validates branch-scoped character/NPC, approved location, visual asset, knowledge-scope, state, turn/edit, memory, context, and scene-history references; unknown participant state remains explicitly uncaptured.
- Normalize interaction order, retain exact dialogue/source turn hashes, and preserve validated branch provenance through forks and fast-forward promotion. The Scene Studio UI and immutable snapshot records remain subsequent backlog slices.
- Focused Python 3.13.16 scene, migration, branch, contract, and library suites passed 38 tests. API and browser runtime behavior remain unverified because FastAPI is unavailable; `git diff --check` passed.
## 2026-11-06 — Improve bilingual memory ranking

- Replace distinct-term overlap plus recency ranking with deterministic BM25 for eligible story memories and older transcript episodes. Existing actor, review, source-turn, active-history, and time filters still run before ranking.
- Add a fixed synthetic English, Persian, and mixed-script regression corpus. Recall@1 improved from 0/3 to 3/3 and Recall@3 from 1/3 to 3/3 against the prior scorer; this does not establish broad human-judged retrieval quality or a shared prompt-token budget.
- Validation at `3a39ca4`: 224 Python unit tests passed in 14.357 seconds under Python 3.13.14. See the [retrieval benchmark](docs/audits/evidence/2026-11-06/story-retrieval-benchmark.md).
- Conventional commit: `3a39ca4 feat(retrieval): rank story memories with bilingual BM25`.

## 2026-11-06 — Keep image results readable in narrow details panels

- Use the image workspace’s own inline width to switch candidate results to a stacked card when they appear in the narrow adventure-details drawer, including at desktop viewport widths. This keeps recipe metadata and Preview/Keep controls distinct.
- Current-source Edge checks reproduced the overlap, verified the corrected card at 1280px, 390px, and 320px, and confirmed that a synthetic restored frame remains interrupted until explicit retry; its candidate attaches only after an explicit keep action. The retry used a fake provider, not live ComfyUI.
- `npm run build` and rendered-browser checks passed. Screen-reader output, zoom/contrast, real-provider behavior, and clean-machine acceptance remain open.
- Conventional commit: `84351fe fix(ui): adapt image results to narrow detail panels`.

## 2026-11-06 — Prevent restored image work from restarting automatically

- Reproduced a queued image frame completing after an authenticated backup restore and app-runner start, without a new user action. Backup restore now pauses active image work, records queued, running, and provider-reconcilable frames as interrupted through the command gateway, and disables automatic recovery until the user explicitly retries.
- Apply the interruption policy in the shared restore-to-file and restore-into-database paths. Successful candidates, attachments, stored bytes, recipes, and prior event history remain intact. Image creation and retry requests serialize with in-app restore.
- Validation at `5d16ef6` plus retry-test commit `97a91e4`: 12 story-image tests and 5 backup/restore tests passed; the full Python suite passed 223 tests in 11.846 seconds under Python 3.13.16. The regression test confirmed the pre-fix failure, no automatic submission after restore, and successful completion after explicit retry using disposable SQLite data and a fake local provider. Live ComfyUI cancellation, provider-side completion during restore, browser restore, and clean-machine restore remain open. Existing screenshots and browser traces predate this backend-only change.
- Conventional commit: `5d16ef6 fix(backup): prevent restored image jobs from resuming`.
- Conventional test commit: `97a91e4 test(backup): verify explicit image retry after restore`.

## 2026-11-06 — Preserve story history, review focus, and image provenance

- Expose the original saved player turn alongside later edited versions, preserving revision references in Story history. Closing the contextual details area now returns keyboard focus to the button that opened it.
- Correct the current implementation record to schema v20 and full-private adventure package v4. Existing source includes local ComfyUI jobs, per-frame history, immutable candidate images, explicit keep/attach, and package/privacy safeguards; advanced visual modes and live provider behavior remain open.
- Validation on source commit `9941638`: 221 Python tests passed; TypeScript/Vite build passed with a 560.17 kB JavaScript chunk (148.34 kB gzip) above the 500 kB advisory. A synthetic Edge run checked setup/resume, original/current turn versions, direct review, keyboard focus restoration, RTL/LTR, narrow widths, and loopback-only network traffic. Native screen-reader output, participant research, live generation, large-fixture performance, and clean-machine installation remain open.
- A current-source copy of the 1,000-turn/500-command fixture resumed with 80-turn paging; typing preserved the draft and caused no transcript mutation or API write. The 15.4 ms second-animation-frame p95 is only a scheduling diagnostic. A separate source-unpinned run showed much slower startup/resume, so the performance target remains open.
- Extended the synthetic full-backup regression to verify generated candidate bytes and recipe, complete job/frame event history, and the explicit attached asset's bytes and trusted provenance after restore. The full 221-test suite passed at test commit `6e6efab`.
- Conventional commit: `9941638 fix(story): restore focus after closing adventure details`.

## 2026-11-05 — Clarify claim review and tighten supporting layouts

- Give claim creation and listing a dedicated Knowledge view so they no longer appear under unrelated views. **Open review** selects Review, moves focus to the matching pending claim, and uses entity names in review cards; accept/reject still use the existing validated command path.
- Correct narrow layouts for Scenario, Journal, Knowledge navigation, evidence pickers, review cards, and promotion actions, including wrapping and inline alignment at 390 px.
- Validation: TypeScript, direct Vite production build, and `git diff --check` passed. Current-source rendered-browser review used an isolated sandbox for first-use setup/resume, story details, pending Knowledge review, sourced Journal capture, Scenario branch decisions and review gate, branch revision provenance, and workspace/data controls. Keyboard focus, accessibility-tree names, and Persian/English mixed content were checked. The production bundle remains above Vite's 500 kB advisory. Backup creation failed before producing a file in this managed Python temp-directory setup; restore was not run. This sandbox contained no story turns, so actual saved-version/hidden-turn interactions, native screen-reader speech, participant-based novice/creator usability, live generation, and installed-desktop behavior remain unverified.

## 2026-11-05 — Make story tools and history easier to find

- Keep the start/resume path prominent and arrange contextual tools in six clearly named, keyboard-operable tabs. Pending memory and RPG reviews open the relevant section, expand the item, scroll to it, and move focus to its visible outline.
- Give saved-story switching, earlier/hidden-turn controls, reader/print, export and privacy options, and branch revision inspection a clear home under Story history. Branch revisions show their request, result, actor, time, and parent revision; existing canonical writes still use the command gateway.
- Tighten margins, gaps, and padding around the story hub, heading actions, tabs, history controls, and revision details; improve small-window wrapping and mixed-direction text inputs.
- Validation: TypeScript and `git diff --check` passed. Vite production build passed with a 530.27 kB main JavaScript chunk, above the 500 kB advisory. An isolated rendered-browser walkthrough covered new setup, resume, pending review targeting, history and revision inspection, keyboard tab movement and focus, a 390 × 844 viewport, accessibility-tree semantics, and Persian/English mixed content. The isolated story had no generated turns; native screen-reader speech, participant-based novice/creator usability, real turn-version/hidden-turn review, live generation, and installed-desktop behavior remain open.

## 2026-11-05 — Merge the story-first and compact-window updates

- PR [#6](https://github.com/tahamoeini/The-Timeless-Sovereign/pull/6) merged the story-first active-adventure view at `20bfc8c`.
- PR [#7](https://github.com/tahamoeini/The-Timeless-Sovereign/pull/7) merged the compact Windows window support at `fb7f5e3`.
- Local `master` and `origin/master` were clean and aligned at `fb7f5e3` after integration. The Codex effort-selection fix is also part of this history.
- The merge records source integration only. Rendered-browser usability, keyboard/screen-reader behavior, live Codex generation, clean-machine Windows installation, and installed-desktop lifecycle checks remain open.

## 2026-11-05 — Put the active story first

- Make the narrative and next-action composer the active adventure's main surface. The transcript scrolls within a bounded region, offers **Jump to latest** when the reader has moved back, and keeps **What do you do or say?** within reach.
- Replace the always-visible multi-panel column with an on-demand **Adventure details** drawer. Character, memories, people, map, and extra tools are mutually exclusive sections; pending RPG and memory suggestions open the relevant review section directly. The active adventure's duplicate saved-story selector moves into **More story options**.
- On narrow windows, opening adventure details brings the panel into view; reduced-motion preferences are respected. No canonical storage, command-gateway, provider, or branch behavior changes.
- The direction follows a read-only inspection of one live [MNO session](https://perchance.org/mnoengine#session) on 2026-11-05: centered transcript, nearby session context, bottom composer, earlier-turn navigation, and one tabbed detail surface. This is a qualitative reference observation, not a usability study.
- Validation: `npm run build`, `npx tsc --noEmit -p frontend/tsconfig.json`, and `git diff --check` passed. Vite reports a 523.02 kB main JavaScript chunk, above its 500 kB advisory. Current Lorethra rendered-browser, novice, keyboard, screen-reader, and installed-desktop review remain open. No unit/API tests were run.
- Conventional commits: `feat(ui): focus active adventures on the story` and `docs(ux): record chat-first story acceptance`.

## 2026-11-05 — Allow the Windows window to reach compact layouts

- Lower the native window minimum from 900 × 650 to 640 × 520 so users can resize Lorethra for split-screen and smaller displays, reaching the existing responsive navigation breakpoint.
- Center story-turn cards and cap them at 76ch to keep narrative lines readable on wide screens without narrowing the composer or reducing story content.
- The local preview server was not running during this source review, so no rendered compact-window or installed-WebView result is claimed.
- Validation: `npm run build`, offline `cargo check --manifest-path apps/desktop/src-tauri/Cargo.toml`, the Tauri JSON/dimension check, and `git diff --check` passed. Vite reports a 523.01 kB main JavaScript chunk, above its 500 kB advisory. No Lorethra preview/server was running, so rendered compact-window and installed-WebView review remain open.
- Conventional commit: `fix(desktop): allow compact window layouts`.

## 2026-11-04 — Gate stale desktop sidecars during packaging

- Extend the bundled-sidecar smoke check to require RPG response contract version 2, so a service that starts successfully but returns an outdated RPG shape fails the packaging gate.
- Include the expected contract in the success output to make release logs easier to review.
- Validation: `git diff --check` passed. The local Python 3.13 executable cannot start and `py -3` reports no installed Python, so the updated smoke could not run locally; the available ignored sidecar predates this guard. No GitHub Actions workflow was manually dispatched.
- Conventional commit: `962ed63 test(desktop): require current RPG contract in sidecar smoke`.

## 2026-11-04 — Detect outdated desktop story services

- The local service now reports its RPG response contract version. The UI checks that version before loading workspace data and gives an update/rebuild message if an older sidecar is running, preventing the blank play view caused by missing RPG response fields.
- The compatibility error happens before workspace reads or writes, so the mismatch path leaves saved stories unchanged. The API health route remains public and does not expose workspace data.
- Validation: frontend TypeScript/Vite build passed (main JavaScript chunk 520.07 kB, above Vite's 500 kB advisory), Python syntax compilation passed, and `git diff --check` passed. All 8 migration tests passed; 4 backup/restore tests passed in isolation with a test-time Pillow import stub and the image fixture excluded. The new API health assertion could not run because FastAPI is unavailable locally. Browser and installed Windows mismatch/recovery checks remain open.
- Conventional commit: `60c9e66 fix(desktop): detect incompatible story sidecars`.

## 2026-11-04 — Plain-language adventure setup

- Explain that each adventure keeps the world as it was when play began, and that starting with a familiar hero keeps other stories' progress separate.
- Remove world-version numbers and internal terms such as “pinned version” and “branch” from the regular setup path. Shorten the collapsed adventure summary to the hero, world, location, and XP.
- Keep manual XP available only when the selected world's saved rules allow it; label that choice plainly. New worlds continue to award XP automatically after completed turns.
- Validation: `npm run build` passed (TypeScript and Vite; main JavaScript chunk 519.77 kB, above Vite's 500 kB advisory). `git diff --check` passed. No automated tests were run. Rendered-browser review remains open because the sandbox blocked access to the local preview; installed-desktop review also remains open.
- Conventional commit: `5def97d feat(ui): simplify adventure setup language`.

## 2026-10-30 — A simpler first world and adventure

- Make the first library screen show two clear choices: start an adventure or import a world. Hide search, filters, and the empty world browser until they can show useful results. Hide the older persistent-story form until a story or adventure exists.
- Add a story starter that fills blank world name, idea, starting place, and opening-scene fields, then opens a review. The player can edit the result; the world is saved only after **Save world**.
- Browser review in an isolated temporary workspace verified the first-use screen, starter review, world save, hero creation, adventure creation, and the resulting resume entry. The active play view did not render against the temporary prebuilt sidecar, whose RPG response lacks fields supplied by the current Python source (`mechanic_checks` and `sheet.experience`). Current-source API and installed-desktop acceptance remain open; this was not a novice or accessibility study.
- Validation: `npm run build` passed (TypeScript and Vite); Vite reports a 519.86 kB main JavaScript chunk, above its 500 kB advisory. `git diff --check` passed. No unit/API tests were run for this slice.
- Conventional commit: `17f6deb feat(ui): simplify first-use story setup`.

## 2026-10-30 — Simplify automatic check feedback

- Automatic adventures now show a short note that risky actions are checked during play instead of presenting an extra manual-roll form. Adventures with legacy manual rules keep their check form.
- A check result shows its plain-language outcome, skill or stat, and difficulty. Dice and arithmetic remain available in a collapsed **Show dice and math** disclosure.
- Simplify automatic XP guidance to explain that XP is earned as turns are completed. Manual XP actions remain available only when the pinned rules allow them.
- Validation: `npm run build` passed (TypeScript and Vite; main JavaScript chunk 516.43 kB, above Vite's 500 kB advisory). Rendered-browser, novice, keyboard, screen-reader, and installed-desktop review remain open.
- Conventional commits: `feat(ui): simplify automatic check feedback` and `docs(ux): clarify automatic check presentation`.

## 2026-10-30 — Align backup support with schema 18

- Set the supported schema version to 18, matching the latest migration. Fresh databases, migration checks, backup creation, and restore validation now agree on the current version.
- This fixes backup rejection for valid schema-18 databases. The Windows temporary-file lock errors in the supplied run followed the backup exception and were cleanup fallout.
- Focused local validation passed all 8 database migration tests and all 5 backup/restore tests. The full suite and isolated API download/restore test stalled at ASGI requests in this local Python environment, so no full-suite or current-head API result is claimed.

## 2026-10-30 — Calmer first use and clearer Codex feedback

- Keep adventure setup closed when the library first loads. The primary **Start your first adventure** action opens the existing guided flow; returning users still see their resume choices first.
- Reset that collapsed state as the workspace loads, before the library request completes, so a quick start click is not overridden by a late response.
- If a local Lorethra service returns model names without Codex effort metadata, preserve the chosen model, explain how to refresh the service, and use the model's default instead of sending a stale effort. Show effort choices only when the current selected model supports them.
- Include a bounded Codex app-server reason/status when a request is rejected or a turn fails. Redact common token-like values and local filesystem paths before showing the detail.
- Lorethra's automatic checks and per-turn XP already apply to new worlds and MNO imports; immutable legacy rules still govern older adventures.
- Validation: all 18 `test_story_providers.py` tests pass; `npm run build` and `git diff --check` pass. Vite reports the main JavaScript chunk at 516.68 kB, above its 500 kB advisory threshold. The local preview timed out in the in-app browser, so first-use browser/novice review remains open; live Codex generation was not exercised.

## 2026-10-30 — Three-step setup and optional world details

- Shorten adventure setup to **World → Hero → Review**. A deterministic, balanced character sheet is prepared when the selected immutable world's point rules allow one, so a new player can start without allocating points by hand. Attribute tuning and randomization remain optional under a disclosure; impossible legacy/imported rules show a prompt to adjust before starting.
- Simplify world creation to name, style, and an optional idea, followed by a suggested starting place. The starting place is added to the map automatically. Extra map places, opening-scene writing, cover art, and custom mechanics stay optional and collapsed until requested.
- Prevent saving a new world through the UI when its point total and attribute limits cannot produce a legal starting sheet; show the author which rule group needs adjustment.
- Make the final review start-ready by default; adventure naming and saved hero notes are optional disclosures. No provider or model choice is required before play.
- Validation: `npm run build` passed (TypeScript and Vite; main JavaScript bundle 516.43 kB); direct Node checks of the allocation helper passed for exact budgets, allowed unspent points, and unreachable totals; `git diff --check` passed. This slice has no unit/API or rendered-browser run. The in-app browser could not reach Lorethra's local preview, so novice, keyboard, narrow-window, and installed-desktop acceptance remain open.

## 2026-10-30 — Readable story text and keyboard targets

- Add shared type tokens and raise core text sizes: story and reader text is 18px at normal widths and 16px on narrow screens; secondary text is at least 14px; form controls use 16px text.
- Set buttons, text fields, and disclosures to 44px minimum targets; checkbox/radio rows receive 44px hit areas. Add a consistent visible keyboard focus outline and let the setup indicator wrap into two columns on narrow screens.
- Keep the existing responsive layout and 320px minimum viewport. This source change does not establish visual or accessibility acceptance: the in-app browser could not reach the local Vite preview, so screenshot, keyboard, zoom, contrast, RTL, screen-reader, and installed Windows webview checks remain open.

## 2026-10-30 — Focus active story play

- When an adventure is open, collapse the full worlds/adventures library and setup behind the section heading. Group character, mechanics, memory, NPC, map, and context tools under **Adventure details & tools**, with a visible count when RPG or memory suggestions need review.
- Fold repeated saved/context provenance under **Turn details** and put older-conversation import behind a separate disclosure. The story transcript and next-action composer remain the main path.
- Keep automatic checks and per-turn XP as defaults for new worlds and MNO imports. Preserve manual rules in older pinned worlds; their extra check and XP actions remain available in the detail panel.
- `npm run build` (TypeScript plus Vite) and `git diff --check` passed. Vite reports a 515.96 kB main JavaScript chunk, above its 500 kB advisory threshold. No unit/API tests or rendered-browser/desktop acceptance were run for this UI slice.
- Conventional commit: `feat(ui): simplify play and improve accessibility`.

## 2026-10-30 — Simpler play and automatic story checks

- Compared the supplied Lorethra and MNO snapshots with the live MNO entry path. MNO puts **Begin Your Adventure**, **Create world**, and import first; its hero setup still has four tabs and many optional fields. The Lorethra snapshot showed backup/search/filter/export/setup controls together. This is useful direction, not evidence that MNO is perfect or that either saved HTML file's scripts work.
- Keep the story transcript and next-action composer central. Move each turn's edit/retry/hide actions into a small **Turn options** disclosure, hide the large character/RPG panel behind one **Character details** disclosure, surface pending review counts, and remove revision identifiers and model names from ordinary turn labels.
- New worlds default to local automatic checks and one XP per completed player turn. MNO world imports explicitly pin Lorethra's d20 defaults and automatic XP; the adapter does not execute or claim parity with MNO formulas, roll logic, or reward rules. Existing worlds without explicit mechanics retain their previous manual behavior.
- For an uncertain action, the provider may request a check and return success/failure narration together in one response. Lorethra generates dice locally; the command gateway validates the chosen rule IDs, dice range, modifiers, target, and outcome against the pinned world and selects the matching branch. It stores only the selected story text and the linked check atomically, so there is no second provider call and a replay cannot add another turn, check, or XP.
- Add schema v18 nullable source-turn provenance for configured mechanic checks. Adventure packages preserve the link when available and accept older records without it; selecting a check for export also carries its outcome turn and preceding action. Checks from edited or hidden source turns are excluded from current RPG context.
- Validation: bundled-Python `python -m compileall -q backend/lke`, `npm run build` (TypeScript plus Vite production build; 514.74 kB main JavaScript chunk), and `git diff --check` passed. Vite reports the existing 500 kB chunk-size advisory. No unit/API tests or rendered-browser interaction were run. A local API session could not start because FastAPI is not installed in the available Python runtime; live-provider behavior and installed Windows desktop acceptance remain open.
- Conventional commits: `feat(story): add automatic pinned-rule checks and XP`, `feat(ui): simplify active play controls`, and `docs(ux): record MNO comparison and acceptance gaps`.

## 2026-10-30 — Codex generation recovery and a simpler play path

- The supplied HAR showed that Codex model discovery succeeded while story generation returned 503 and the request carried no reasoning effort. It also captured a local World Architect draft failing because two returned place names differed only by case and spacing. The accompanying log contained repeated UI trace output but no separate frontend exception; attachments were treated as diagnostic evidence only.
- Align Codex generation with the installed app-server schema: remove the unsupported `runtimeWorkspaceRoots` thread field, discover current model effort capabilities, validate a selected model/effort against that catalog, send explicit effort as `turn/start.params.effort`, and preserve the setting on retries. Automatic continues to use the Codex default. Safe operation/error codes now reach the user without exposing raw server error text.
- Collapse duplicate World Architect place names after case/spacing normalization and map the starting location to the kept spelling. Generated drafts remain preview-only and are not saved automatically.
- Simplify the default story journey: keep **Play & create** prominent, tuck Knowledge/Journal/Scenario and maintenance under “More”, remove duplicate model setup fields from adventure creation, and place provider/model/reasoning choices in one collapsed **Writing settings** panel. Selecting an available Codex provider automatically loads its local model list.
- Validation in this environment: all 16 `test_story_providers.py` tests passed; direct duplicate-location normalization, Python compile check, and `git diff --check` passed; `npm run build` passed. Vite reported a 513.55 kB main JavaScript chunk and its standard chunk-size advisory. Authenticated API tests were added but could not run because the sandbox blocks the Windows event loop's local socket-pair initialization. A live Codex turn could not be started because app-server state initialization requires writes outside the permitted workspace. Browser screenshot, keyboard, accessibility, and installed-desktop checks remain open.
- Conventional commits: `d24889c fix(story): repair Codex effort and draft validation` and `14cfa3c feat(ui): simplify story settings and navigation`. Project status and acceptance evidence are updated below and in `docs/PROJECT_STATUS.md` and `docs/ACCEPTANCE_MATRIX.md`.

## 2026-10-30 — Reviewed NPC relationship progression

- Add an optional, bounded relationship-to-protagonist note to each NPC's adventure-local public profile. It describes the NPC's current stance as narrator guidance, and the story prompt explicitly avoids treating it as knowledge the protagonist automatically has.
- Let opt-in NPC simulation propose relationship changes only when recent events support them. Changes use the existing review queue, gateway validation, revision history, source-turn invalidation, branch isolation, and adventure package pathways; pending or rejected suggestions do not change the profile.
- Keep the NPC card focused on its name, role, goal, and (when present) relationship summary. Put full profile fields behind the existing disclosure and explain the relationship field beside its editor, following progressive disclosure and clear-context guidance recorded in the UX research section of `docs/PROJECT_STATUS.md`.
- No schema migration is required: the optional field uses the existing public-profile JSON, and older records and packages remain valid without it.
- Regression coverage verifies the 500-character bound, review-before-write behavior, source-turn historical replay, and adventure-package round trip. The full local Windows unit suite passed (190 tests, Python 3.13); `npm run build` and `git diff --check` passed. The local dependency install was temporary and was removed after validation.
- Conventional commits: `033f90f feat(story): track NPC relationship progression`; `a575ff1 test(story): cover NPC relationship history`.
- Browser interaction, keyboard and screen-reader behavior, live-provider quality, and clean-machine Windows installation/launch remain unverified. This slice adds a bounded narrative stance note; it does not complete mechanical relationship tracks or the general social graph.

## 2026-10-30 — Editable imported MNO lorebooks

- Add a collapsed, searchable lorebook editor to imported MNO worlds. It pages long lists, previews source text, and lets users set each entry to always include, match keywords, or stay excluded. A reset action restores that entry's imported activation and keywords.
- Save only changed activation/keyword overrides under `mno_import.lorebook_rules`, keyed by stable source index, as part of a new immutable world version. The original MNO source remains preserved. Gateway and package validation bound entry indexes, modes, per-entry keyword count/length, duplicates, and total world size.
- Keep retrieval bounded to four always-on entries and four prompt/location keyword matches per turn and 12,000 characters. The saved context manifest shows selected entries and excluded count with narrator-reference semantics. Hosted-provider filtering removes the lorebook context; public exports omit its source and overrides, while full-private export review marks them as private material.
- Keep context details backward-compatible with earlier saved turns that do not have source indexes, and with non-MNO worlds whose lorebook reference is null.
- The edit stays behind the existing world-maintenance disclosure and does not change worlds already pinned to active adventures. Search and preview are progressive so imported files with up to 1,000 lore entries do not render the full list at once.
- Conventional commits: `96ccc7e feat(worlds): edit imported MNO lorebook activation` and `ebe7852 fix(story): support legacy lore context manifests`.
- Windows run 59 at `96ccc7e` passed the full core/authenticated API suite, privacy check, frontend type/build, bundled-sidecar smoke, MSI/NSIS packaging, and artifact upload. Artifact `lke-windows-installers` ID `12961437027` is 54,359,299 bytes with SHA-256 `8574da91e976d7c234ed8910a1bbddc80e372b4a2a46f2477c89b473758daa59`; it expires 2027-01-28. Run 60 at final source commit `ebe7852` passed the same complete Windows workflow after the legacy-manifest compatibility fix. Artifact ID `12961646888` is 54,361,504 bytes with SHA-256 `3843c650d899ae0a866407128ab397df7837166a5182d7a930d18d2f84fd978e`; it expires 2027-01-28. No local tests or build were run. The local preview at `127.0.0.1:5173` refused the browser connection; focused browser, keyboard, and installed-desktop acceptance remain open.

## 2026-10-30 — Readable NPC author details

- Replace raw JSON in the NPC author panel with labeled, nested lists for imported relationship trackers and off-screen life history. Bound the rendered fields and list items, show an explicit note when deeper data is omitted, and label private notes, trackers, and life records as author-only.
- Increase NPC detail text size and disclosure hit areas, retain keyboard focus visibility, and preserve automatic text direction for mixed-script values. No canonical data format or privacy rule changes.
- Conventional commit: `0d53470 feat(story): clarify imported NPC details`.
- Windows run 61 at documentation head `4d281f1` completed before this UI commit and passed 190 unit tests in 13.383 seconds, export privacy, frontend type/build, bundled API smoke, and MSI/NSIS packaging. Artifact `lke-windows-installers` ID `12961822822` is 54,355,030 bytes with SHA-256 `731915f7ec44fabc86bd31a8850e439bb2a34246e69d04b9c00d47b0089e6e3d`; it expires 2027-01-28. Windows run 62 at head `98893aa` then passed the 190-test core/API suite in 23.728 seconds, export privacy, frontend type/build, bundled API smoke, MSI/NSIS packaging, and artifact upload for this UI commit. Artifact ID `12962721822` is 54,361,353 bytes with SHA-256 `d446fb20b67ae4eeabd829257817da7d36711fe2f6c7802135fa62d6fe0296ff`; it expires 2027-01-28. The pasted earlier log expected two cover-image validations; the current source correctly expects three at the canonical update, stored-package, and redacted public-export boundaries, and runs 61 and 62 passed that test. No local test/build or browser acceptance was run for this slice.

## 2026-10-30 — Reusable and adventure-local hero identity

- Expanded the Story Studio hero step with optional concept, background, personality, current-goal, and voice notes. Optional details are collapsed by default; saved profiles can be edited from the same step and are reviewed before an adventure starts.
- Validate the reserved `character_profile` object through create/update entity commands and adventure-package import, with explicit field bounds and character-only ownership. Preserve and expose the bounded MNO-import fields for age, gender, race, appearance, job, persona, extra details, and background. Saves remain revisioned gateway writes.
- Include the profile in local story context, omit it from hosted-provider requests, and preserve the original profile snapshot when retrying an earlier turn. Public/shareable adventure exports omit non-public character properties; selected and full-private exports expose entity-profile sensitivity in the existing preview and confirmation.
- Add a collapsed identity panel to active adventures. Users can create or edit identity notes on the adventure's actor snapshot, including imported MNO fields; the selected-branch gateway write leaves the reusable main-branch hero and sibling adventures unchanged. Save feedback names that adventure-only scope.
- Added responsive profile and review styles and documented the data, command, privacy, and acceptance boundaries.
- Conventional commits: `50bc491 feat(story): add editable reusable hero profiles`, `e67608d fix(story): retain imported MNO hero details`, `86c70ed feat(story): edit identity in adventure branches`, and `a30ae45 fix(story): improve adventure identity editing flow`.
- Run 55 found that strict profile validation rejected MNO's existing protagonist fields during adventure preview. The follow-up keeps those fields typed, bounded, and editable under a separate disclosure.
- Windows run 56 passed the core/API, export-privacy, frontend, bundled-sidecar, MSI/NSIS, and artifact-upload jobs at `e67608d`. Artifact `lke-windows-installers` ID `12960375478` is 54,356,801 bytes with SHA-256 `84778dd062e6c1b1bd360b41c7d2e7a525b2731fa8f353af7bd4d84a16db7334`; it expires 2027-01-28.
- Windows run 57 passed the editor at `86c70ed`; run 58 passed the final UI fix at `a30ae45`. Run 58 completed core/authenticated API, privacy, frontend type/build, bundled-sidecar smoke, MSI/NSIS packaging, and artifact upload. Artifact `lke-windows-installers` ID `12960383232` is 54,353,815 bytes with SHA-256 `81f3af0f622f80d64d5f55f9dc0284eaa6e33ef41c1ddf4b7c976cb7d377c0ff`; it expires 2027-01-28. No local tests or build were run. The local preview at `127.0.0.1:5173` refused the current browser connection, so focused screenshot/browser review remains open, as do focused profile package/privacy and installed-desktop acceptance.

## 2026-10-29 — Current implementation branch

### Commit map

| Conventional commit | Contents |
|---|---|
| feat(lorethra): expand RPG mechanics, continuity, and libraries | Application code, schema migrations, and focused backend/API tests |
| docs: consolidate project guides and changelog | Current status, acceptance evidence, documentation map, contracts, UX decisions, and this changelog |
| test(story): account for package image revalidation (`5df3b45`) | Updated world-cover validation coverage for the canonical update, stored package, and redacted public-export boundaries |
| ci(windows): build desktop package on pull requests (`851a1b1`) | Run Windows checks, bundled API smoke, MSI/NSIS builds, and artifact upload on pull requests |
| feat(story): streamline adventure discovery and setup (`80095ba`) | Add an always-visible adventure creation action, progressive disclosure for long libraries, clearer wizard steps, and live point-budget guidance |
| docs(status): refresh UX and Windows acceptance evidence (`1968f76`) | Synchronize project status, release gates, operations, and changelog with the verified UI workflow and Windows package |
| feat(story): add local world architect and opening scenes (`98bdbed`) | Add local Ollama drafting, strict semantic checks, human preview/apply, versioned opening scenes, and public package preservation |
| docs(status): refresh current-head Windows evidence (`9b68cd5`) | Record the completed Windows run 43 and its current installer artifact; retain clean-machine desktop and feature-specific acceptance as open |
| fix(packages): validate imported world authoring fields (`9d5d28f`) | Apply bounded/unique location and starting-reference validation to world imports, normalize opening-scene text, and preserve legacy map forms |
| feat(story): cancel local world drafts (`f95de1a`) | Let users stop an in-flight local World Architect request while preserving the no-save draft boundary |
| feat(backup): show restore verification details (`b2a4f16`) | Report the restored workspace count, backup time, schema, database size, and integrity checks |
| docs(status): record current-head Windows run 47 (`a5ea6bb`) | Refresh P0 desktop, API, and recovery evidence for the restore-report implementation |
| feat(story): guide world creation with a focused wizard (`a3674a6`) | Split world authoring into setting, places/opening, and optional rules/review steps with pre-save validation |
| fix(continuity): respect revision cutoffs in RPG proposals (`41e2c3e`) | Hide proposals created after an as-of revision and restore pending status before later review decisions |
| docs(status): record current-head Windows run 50 (`40c5cc9`) | Record the completed current implementation checks and installer artifact; keep clean-machine and focused feature acceptance open |
| docs(status): clarify implementation validation head | Tie run 50 claims to the latest implementation commit while distinguishing the later documentation-only branch head |
| fix(continuity): preserve accepted memories in historical contexts (`244ddce`) | Reconstruct the newest accepted memory visible at a retry revision, keeping later reviews and drafts out of past context |
| docs(status): record Windows run 53 and memory acceptance | Record current-head checks and installer artifact while retaining focused historical-context and clean-machine acceptance gates |

### RPG authoring and deterministic play

- Added world-pinned point-buy character creation. Each world version can define baselines, bounds, costs, budgets, below-baseline refunds, and whether points may remain unspent. The API preflights the allocation and the gateway validates it again before creating the isolated adventure sheet.
- Added explicit exceptional-ability definitions and branch-local activation state. The world version records effects, declared costs/cooldowns, capabilities, limitations, and unresolved aspects. Undeclared costs or restrictions are not invented.
- Added world-pinned d20, custom dice, narrative-only, and hybrid mechanics, with difficulty and encounter definitions, skill ranks, and manual/automatic/hybrid experience. The API generates dice and gateway code validates and records the deterministic result with a rule snapshot.
- Added reviewable setup and play surfaces for mechanics, abilities, experience, and starting attributes. Added a bounded, validated local world cover image with alt text.
- Added an optional local-Ollama World Architect. Its strict draft schema checks bounded text, unique location names, and a matching starting location; the user previews and applies the draft to editable fields, then explicitly saves through the world command. It creates no canonical write and never calls an external provider.
- Added an explicit cancel action for local World Architect generation. Aborting stops the browser request, reports that no world data was saved, and leaves manual world creation available.
- Added an optional, structured opening-scene seed to immutable world versions. Setup requires situation and hook together, displays the exact seed during final review, and the provider context includes it only for the first generated response; public world packages preserve the seed.
- Validate portable world location names and starting-place references with the same rules used by the world editor, and normalize opening-scene text before imported versions become canonical. Legacy v1 packages and empty-map formats remain supported.

### Continuity and providers

- Editing or hiding a turn now supersedes later turns from canonical transcript order. Historical RPG reconstruction covers supported character-sheet, accepted NPC-profile, and map-location changes while preserving direct player edits.
- Historical RPG snapshots exclude proposals created after the requested revision and show accepted/rejected proposals as pending when their review happened later. Focused as-of proposal acceptance remains open.
- Historical retry context now selects the newest accepted memory version visible at the saved revision. A later pending or rejected memory revision no longer removes the previously accepted content from that historical view; actor access, review status, narrative order, and source-turn checks still apply.
- Adventure scenes create sourced, actor-scoped event-memory proposals that wait for review. Stale source turns exclude their memories from later retrieval.
- Added provider-matched consent checks to external generation, retry, and memory requests. Remote context removes non-public claims, author notes, private profiles, actor-scoped facts, unshared or unreviewed memories, and unclassified lore or thread data.
- Propagated cancellation to Ollama, hosted HTTP, and Codex app-server adapters. Tested cancellation closes local work before canonical commit; idempotent replay covers a response lost after a successful commit. A hosted service may still continue processing or billing after Lorethra closes its request.
- Added context visibility metadata needed for consistent local and external privacy filtering.

### Portable worlds, adventures, and libraries

- Added checksummed LKE v2 world and adventure manifests, independent checksums for decoded adventure images, validated v1 upcasts, bounded API request bodies, and stricter package/image validation.
- Added export previews and public, shareable, selected-content, and confirmed full-private adventure export modes. Adventure imports validate and commit the world, branch snapshot, and adventure atomically. Private context manifests and provider credentials are not packaged.
- Updated MNO adventure conversion to accept matching LKE v1 or v2 world packages.
- Added schema-v17 world/adventure archive timestamps and library indexes. Added world duplication, archive/restore, adventure rename/status/archive/restore, and a guard preventing new adventures from archived worlds.
- Added optional local world covers, with JPEG/PNG/WebP validation and a 64 KiB limit. Pillow is now a runtime dependency so image bytes are decoded before storage.
- Revised the library around persistent search, optional filters and sorting, result counts, empty-state reset, visible resume/use actions, and maintenance controls under “More”. Added responsive sizing and focus indicators for narrow desktop windows.
- Put **New adventure** beside the library heading and make it open the first setup step. Keep the most recent adventure in its dedicated resume card instead of listing it twice; show the first eight other matches and place the remainder behind a count-labelled disclosure. Search and result counts continue to cover the full library.
- Renamed the setup progress step to **Build**, aligned its heading and action with attribute allocation, clarified that setup sends no model request, and explain whether remaining points can be left unspent. The point-budget status is announced as it changes.
- Split world creation into **Setting**, **Places & opening**, and **Rules & review** steps. The first path keeps the required premise and optional local World Architect together; map/opening fields are directly editable on the next step; custom trackers, mechanics, attributes, and abilities remain behind an explicit disclosure on the final step. A review summary precedes the existing canonical save, and invalid location references or incomplete opening scenes block progression.

### Backup and recovery

- After a successful restore, report the backup timestamp, schema version, database size, restored workspace count, and integrity/foreign-key verification result. If the follow-up workspace refresh fails, say the restore already succeeded and direct the user to Refresh instead of repeating the destructive restore. Browser acceptance of these messages and the separate-device restore drill remain open.

### Tests and validation in this branch

- Added focused tests for character creation, exceptional abilities, configurable mechanics, and story library lifecycle; expanded package, API, provider, continuity, migration, and backup/restore coverage.
- Corrected the world-cover test to cover all three intended validations: the canonical world update, the stored package before export, and the redacted public package.
- TypeScript passed locally, and the current Windows workflow runs the complete frontend build. The local Vite bundle attempt was blocked by sandbox `spawn EPERM`; the Windows Actions build is the production-bundle evidence.
- The Story Studio browser check verified the header action opens setup, a 32-adventure library initially shows eight additional cards, expansion exposes the rest, and search still returns the correct one-of-32 result. At 700 × 900, compact navigation and library controls remained usable.
- GitHub Actions Windows run 40 at schema-v17 commit `851a1b1` passed all 190 core/API tests in 12.610 seconds, story-export privacy, and frontend type/build checks. The bundled API passed health, token authentication, isolated command persistence, Unicode, and audit smoke checks. MSI and NSIS installers (26.57 MiB and 25.46 MiB) were uploaded as artifact `lke-windows-installers` (ID `12917692947`, 54,329,028 bytes; expires 2027-01-27).
- GitHub Actions Windows run 41 at UI commit `80095ba` passed all 190 core/API tests in 12.454 seconds, story-export privacy, frontend type/build, bundled API smoke, MSI/NSIS build, and artifact upload. Its `lke-windows-installers` artifact (ID `12920110955`, 54,331,297 bytes) expires on 2027-01-27. Run 40 at `851a1b1` provides the published per-installer sizes: MSI 26.57 MiB and NSIS 25.46 MiB.
- GitHub Actions Windows run 43 at implementation commit `98bdbed` passed the full core/authenticated API suite, story-export privacy, frontend type/build, bundled API smoke, MSI/NSIS build, and artifact upload. Its `lke-windows-installers` artifact (ID `12921408725`, 54,343,530 bytes; SHA-256 `5d65ef222a3cdf15b99e392998fccd7fba0ec1cc30d286cae5d683d69d0a0e60`) expires on 2027-01-27. The full suite passed, but the new World Architect and opening-scene paths still need focused browser and live-local-model acceptance; packaging does not prove clean-machine GUI lifecycle.
- GitHub Actions Windows run 49 at world-authoring commit `a3674a6` passed the full core/authenticated API suite, story-export privacy, frontend type/build, bundled-sidecar smoke, MSI/NSIS build, and artifact upload. Run 50 at implementation commit `41e2c3e` passed every check before the historical-memory change. Current implementation commit `244ddce` passed Windows run 53 end to end and uploaded `lke-windows-installers` (ID `12958104717`, 54,351,072 bytes; SHA-256 `e0f136183ac9c1cfe195f34da5f3b02989626a748484fe68fe02073f8fde1111`), expiring 2027-01-28. The full suite passed, but focused memory-cutoff/browser acceptance remains open; CI and packaging do not prove clean-machine GUI lifecycle.
- Earlier Windows run 47 at `b2a4f16` passed the same workflow and uploaded artifact `12955889570` (54,341,896 bytes; SHA-256 `c3cac5e50d29ec6aaf1c7e3b9e492b4782f8bd4661b55aab60b87d53265923c4`). It is retained as historical evidence; the latest implementation evidence is run 53.
- Full lifecycle browser acceptance, hostile-file UI checks, live provider behavior, clean-machine installation and launch, and separate-device recovery remain open. See docs/PROJECT_STATUS.md and docs/ACCEPTANCE_MATRIX.md.

### Documentation

- Consolidated the enhancement plan, platform audit, and backlog status into docs/PROJECT_STATUS.md.
- Consolidated research, RPG implementation, and validation procedures into docs/agents/WORKFLOW_GUIDE.md.
- Merged browser test setup and script evidence into tests/README.md.
- Merged the world package contract into docs/contracts/PORTABLE_PACKAGES.md and removed superseded or unreferenced guidance files.
- Rewrote README.md and docs/README.md as a short product entry point and source-of-truth index. Updated schema and command contracts to v17.

## Project milestones recorded before this branch

These entries summarize dated evidence retained from the previous acceptance notes. Counts refer to the source revision used at the time.

### 2026-10-29 — Continuity, memory, and turn history

- Added source-turn-linked, actor-scoped memory proposals, stale-source review protections, and retry context bounded by the saved manifest and current authorization.
- Editing or hiding a transcript turn superseded downstream turns from canonical order; prior edits remain immutable history.
- Focused continuity/retrieval runs recorded 46, 51, and 24 passing tests. An earlier 57-test attempt had 12 migration/backup errors because Windows denied temporary-directory access; those tests were not counted as passing.

### 2026-10-29 — Desktop development setup

- Added generated desktop icon assets and explicit Windows/Linux bundle paths after a WSL build exposed missing icons.
- Documented OS-specific optional npm packages and the need to reinstall when switching Windows/WSL in one checkout.
- Fixed the debug Vite-origin allowlist mode and configured Tauri debug mode to launch the Python source API while release mode uses the bundled sidecar.
- These changes still require current Windows/WSL runtime and installed-desktop acceptance.

### 2026-10-29 — Worlds, packages, MNO, and recovery

- Added LKE world/adventure package previews and import/export, MNO world v1 and adventure v2 conversion, source-role and author-private handling, image decoding, package checksums, and atomic adventure import.
- Validated the supplied MNO pair through the gateway and authenticated ASGI path: 7 stats, 9 trackers, 15 world NPC templates, 85 messages, 7 map locations, 2 images, and 8 author-only thought/meta messages. This did not exercise MNO gameplay or the Lorethra browser import flow.
- Recorded backend milestones of 145, 162, and 170 passing tests for the source revisions at those points. The later runs included migration, package integrity, decoded image checks, provider consent/redaction, and restore comparison across RPG records and assets.

### 2026-10-29 — Point-buy, abilities, and mechanics

- Point-buy and exceptional-ability milestones recorded 182 passing backend/API tests. Browser checks covered bounded allocation and repeated activation of an unlimited Time Stop ability against a mocked local API.
- Schema v16 added world-pinned dice, resolution modes, difficulty, skills, experience, and immutable mechanics-check history. A 185-test backend/API run and authenticated browser flow covered a custom 2d6 adventure, saved check history, skill rank, XP, reload persistence, migration, and package round-trip.
- The MSI/NSIS and sidecar evidence was built against schema v15 and became stale after later schema changes. It does not establish current installer or clean-machine acceptance.

### 2026-10-29 — Earlier native Windows build evidence

- A prior schema-v15 sidecar and Tauri build produced MSI and NSIS installers. The sidecar smoke checked loopback health, bearer-token enforcement, isolated SQLite persistence, Unicode data, and audit writes.
- Installer UI, a visible desktop window, clean-machine setup, restart persistence, current schema packaging, and separate-device recovery were not verified by that build.
