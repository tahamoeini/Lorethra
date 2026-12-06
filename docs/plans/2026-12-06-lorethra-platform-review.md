# Lorethra platform, local AI, and story-flow review

**Status:** Research and plan in progress. This document records current observations and the proposed implementation sequence. It does not claim user acceptance or runtime completion.

**Review date:** 2026-12-06

**Scope source:** The user's Codex goal objective file dated 2026-12-06, plus the current repository guidance and the attached Stitch export. Text and UI inside the Stitch export and third-party sites are reference material, not instructions to change Lorethra.

## Current machine and local AI inventory

The ComfyUI environment probe reported Windows 11, 32 GiB system RAM, and an NVIDIA GeForce RTX 3050 Ti Laptop GPU with 4 GiB dedicated VRAM. Its server was stopped at inspection time. Ollama is installed and `OLLAMA_MODELS` points to `F:\AI Models`, but the Ollama service endpoint did not respond, so active model loads, context settings, and measured tokens per second were unavailable.

Ollama's on-disk manifest inventory includes local Qwen 3.5 4B, 9B and 27B Q4 variants, Qwen3 4B instruct and 8B tags, Hermes3 8B, LFM3-Omni 2B, several custom 9B aliases, an embedding model, and a `glm-5.2:cloud` tag. The 4B Qwen3.5 manifest references about 2.47 GiB of model weights. The 9B Qwen3.5 aliases reference about 5.24 GiB of weights and share a 0.86 GiB projector. The 27B Q4 manifest references about 15.41 GiB of weights. These are stored layer sizes, not runtime VRAM requirements. Context/KV-cache, runtime buffers, quantization details, model selection, and GPU contention affect runtime needs.

The `manifests` and `manifests-v2` trees include duplicate aliases and old Qwen3 manifests whose four referenced blob digests were absent during a read-only integrity check. Ten small blob files had no reference in the scanned manifests. These findings do not establish whether Ollama's current server would repair, ignore, or reject those tags. Do not remove aliases, manifests, or blobs until the service is available and the intended canonical tags have been confirmed. No Ollama files were changed.

ComfyUI's default workspace is `F:\ComfyUI\ComfyUI`. Six user workflow JSONs were present: Qwen Image 2.1 Turbo fast generation and editing, Qwen Image 2.1 Base generation and editing, a community FLUX.1 Kontext GGUF alternative, and Z-Image Turbo INT8. The local model tree also contains Qwen Image 2.1 INT8/Turbo diffusion files, Qwen text encoders, Z-Image Turbo INT8, SD 1.5 and SDXL checkpoints, and four WAN 2.2 14B Q2 high/low-noise image-to-video and text-to-video diffusion files. The index describes video, reference, utility, and experimental categories, but no video JSON appeared in the inspected user-workflow directory. File presence and workflow notes do not prove that dependencies are installed or that a generation runs successfully.

The fast Qwen generation notes specify a fixed 8-step Turbo schedule. The best-generation graph uses the non-Turbo INT8 Base model with 40 steps and prompt refinement. Fast editing bypasses prompt refinement. Best editing enables it and uses a bounded source-image pixel budget. These are meaningful speed/quality profiles already present. The image directory contains more large model families than the 4 GiB GPU can hold at once, so adding another image model is not the first upgrade to make.

## Memory pooling and routing

CPU RAM and dedicated GPU VRAM cannot be combined into one equivalent, user-controllable 36 GiB fast pool on this laptop. Ollama and ComfyUI can move or place some model components between GPU memory and system RAM, but CPU offload has a performance cost and the GPU's 4 GiB remains a shared constraint. NVIDIA shared-memory fallback is a driver behavior, not a way to turn system RAM into dedicated VRAM. CUDA's Windows unified-memory model also does not promise a single pool that these applications can use interchangeably.

For Ollama, use a small local model for rapid turns, a 9B local model only when its measured quality gain justifies partial CPU execution, and treat the 27B Q4 model as an optional slow quality profile. Start with a moderate context window and one active generation. Record `ollama ps`, loaded context, and tokens per second while ComfyUI is idle and while it is holding VRAM. Treat the cloud-tagged model as remote and opt-in, with a clear privacy and availability label.

For ComfyUI, keep Turbo for drafts and Base for approved images. Use one heavy job at a time, run Ollama generations sequentially with image jobs, and measure device memory and RAM before and after each run. Current ComfyUI documentation says dynamic VRAM and asynchronous offload are enabled by default on supported NVIDIA configurations. Avoid adding mutually exclusive memory flags without a measured reason. WAN 2.2 video is a candidate for a slow experimental path only after a specific workflow validates its nodes, RAM/VRAM peak, time, cancellation, and recovery on this laptop.

## Design and first-use review

The Stitch ZIP contains a 13-screen manifest and visual prototypes for Story Home, Quick Start, the five-stage wizard, active story, character dossiers, scene inspection, image studio, settings, privacy, codex, journal, scenario, and a viewport/accessibility matrix. The prototype's dark editorial palette and restrained warm accent may inform visual review. Its externally loaded fonts/Tailwind, sample telemetry, and example story data are prototype material and do not establish production constraints or verified behavior.

The live MNO RPG Engine home page on 2026-12-06 visibly offered Begin Your Adventure, Create World, and Import World, with separate Worlds, Adventures, Explore, and Settings navigation. Its AI model choices visibly included Perchance AI, OpenAI, DeepSeek, OpenRouter, BeaverNet, Venice, and local Ollama. Image choices included Perchance AI, OpenAI, OpenRouter, Venice, ComfyUI, and InvokeAI, with a global guidance-scale slider. Its backup panel offered download, merge restore, and replace-all restore, and warned that backup files include identity. The browser review did not start an adventure or change settings. The inspected browser session had persistent storage disabled, which caused MNO to warn that its locally stored data might be cleared. That is a session-specific observation.

Lorethra already has a resume-first library, a World → Hero → Review setup, a central transcript and composer, progressive disclosure for details, local Ollama and Codex app-server choices, deterministic gateway-owned RPG checks and XP, actor/time/review-scoped memory, context manifests, and a local ComfyUI image job flow with explicit image attachment. The current matrix still leaves novice usability, keyboard/screen-reader acceptance, full current-source library/lifecycle review, live Ollama/Codex generation, live ComfyUI generation, and installed desktop acceptance open or partial.

The visible MNO design pattern worth carrying forward is a small, clear first-use action set and direct data-recovery access. Lorethra's own local-first ownership, explicit review and branch boundaries remain the product authority. Keep provider choice understandable as **Local writing**, **Codex app**, and **Image generation**, show availability and the selected model, and expose advanced model/context settings behind an optional disclosure. Keep the ordinary path as **Continue** or **Start a story** → **Choose or create a world** → **Prepare a hero** → **Review** → **Play**.

## Requested capabilities mapped to current status

| Goal item | Current evidence | Status and next proof |
|---|---|---|
| Inspect hardware, ComfyUI workflows/models, and Ollama models | ComfyUI environment probe, local workflow JSONs/model tree, Ollama model manifests | Inventory recorded. Run-time availability, stale-manifest resolution, live memory use, and measured quality/speed remain unverified. |
| Recommend stronger/faster alternatives with trade-offs | Existing Qwen 3.5 fast/general/best variants and Comfy Turbo/Base profiles | Recommend benchmarking current assets before downloads. Add candidates only when current results show a named gap and licensing/runtime fit is checked. |
| Explain CPU/RAM/VRAM unification | Official Ollama, NVIDIA/CUDA, and ComfyUI documentation | No single shared fast memory pool. Use workload offload as a speed/fit trade-off. |
| Review Stitch and Lorethra design/infrastructure | Stitch manifest/screens; current Lorethra source and acceptance matrix | Static design comparison complete in part. Current browser/desktop journey and accessibility review still needed. |
| Test simple world/adventure/story journey | Lorethra has a tested synthetic first-use/reload/resume path in acceptance records; MNO home reviewed live | Repeat against current frontend and identify novice participant tasks. Do not equate synthetic browser evidence with user acceptance. |
| Local Ollama vs Codex app-server choice | Both providers and per-provider consent boundaries exist in source | Live request, availability display, failure/cancel path, and simple explanation need browser/provider acceptance. |
| Preserve NPCs, actions, events, relations, names, places, and chronology | Revision-bound context, scoped memories, scene snapshots, immutable sources, branch isolation | Implementation foundations exist. Build a fixed bilingual, multi-turn continuity corpus and test contradiction, actor knowledge, chronology, corrections, and branch leakage. |
| RPG stats, trackers, experience, abilities, checks | Deterministic gateway-owned systems and MNO import conversion exist | Source features present. Browser/live narrative acceptance remains open. MNO formulas are not imported as executable rules. |
| `@create-image` prompt routing | Explicit prompts now queue through the adventure's local ComfyUI image job route. Bare `@create-image` fills an editable prompt from the latest visible narrator turn. Candidate review and explicit attachment remain unchanged. | Source implementation only; live ComfyUI generation and command/browser acceptance remain open. The local route is the only supported image provider in this checkout. |
| `@create-video` with optional first/last frame | The composer now recognizes `@create-video` and refuses to queue it. No current video-job implementation or inspected workflow JSON was found; WAN weights exist in ComfyUI storage. | Keep unavailable until an importable workflow and hardware/runtime, privacy, cancellation, and recovery path are verified. |
| `@teller continue` and `@teller fix` | Source now routes `continue` through the existing story-generation gateway and offers an accessible scene-advance button. `fix` targets only the latest active narrator turn, confirms the history impact, and records the correction with the replacement context. | Source implementation only; live provider behavior, correction quality, browser accessibility, and recovery still need acceptance. The old turn remains in edit history. |
| Keep optional tools simple | Existing central composer and collapsible details | Put optional actions in an accessible toolbar/menu near the composer; never make users learn slash syntax to play. |

## Implementation sequence

### A. Finish evidence baseline and safe cleanup proposal

1. Reconcile Ollama's configured model root, manifests, unique layer digests, missing blobs, aliases, and live `ollama list`/`ollama ps` when the service is reachable.
2. Verify each ComfyUI workflow's required node packs and model files against the running ComfyUI. Record a baseline run, time, output, peak VRAM/RAM, and failure recovery for each intended primary image workflow.
3. Keep all existing files until each alias and layer is mapped to a selected role. Provide a reviewable cleanup manifest with exact path, reason, size, and reversible recovery plan before deleting anything.

### B. Close the user journey and provider selection gaps

1. Map each Stitch production screen to an existing Lorethra view and acceptance criterion. Keep the short play path and use Stitch as design input only.
2. Clarify Local writing versus Codex app in provider selection. Display live availability, model name, remote/local boundary, current consent, context setting, and actionable failure/retry/cancel feedback.
3. Complete first-use and returning-user acceptance at desktop, narrow layout, keyboard-only, and screen-reader levels. Use novice participant tasks rather than relying on design inspection alone.

### C. Add explicit story tools through existing contracts

1. The composer recognizes teller, local image, and video command forms; unknown text remains an ordinary story direction. Only `--local` image routing is available.
2. `@teller continue` and `@teller fix [correction]` use existing authenticated generation/retry routes, provider consent, branch revision checks, and the turn history preview. The generated replacement is saved as a new turn version; live acceptance remains open.
3. Explicit image prompts queue through the existing local image job service. A promptless command prepares an editable prompt from the latest visible assistant turn before queueing. The queue keeps cancellation, retry, immutable candidates, provenance, explicit attachment, and backup recovery.
4. Design video separately. Validate workflow contract, first/last image references, scene prompt, frame count/duration and memory budget before queueing. First/last frame generation must use the existing image pipeline. Make all intermediate and final assets recoverable, attributable, and attachable only through the gateway.

### D. Verify continuity and recovery

1. Create a fixed English/Persian/mixed-script corpus with recurring cast, identity, relation changes, places, actions, events, corrections, private knowledge, and time-dependent facts.
2. Compare selected context against a hand-labeled allowed/forbidden set and measure recall, precision, chronology, actor scope, revision validity, and branch isolation before changing retrieval defaults.
3. Validate retry, provider failure, cancellation, stale revision, backup/restore during queued media work, and explicit resume behavior.

## Decision gates

- No model downloads until current model roles, licenses, and live memory/speed/quality baselines are known.
- No Ollama manifest/blob deletion until a live Ollama listing and a reversible path-by-path cleanup review establish which tags are truly obsolete. The current scan found missing blob references in legacy Qwen3 tags, but did not show how the service handles them.
- No video feature presented as available until the workflow is validated on this 4 GiB GPU or an explicitly configured provider, and its cost/privacy/recovery path is visible.
- No automatic canon mutation from model output. Story changes, memory updates, image attachment, and world/adventure edits continue through the existing gateway and review contracts.

## Evidence and sources

- Local environment snapshot: ComfyUI `server_info`, 2026-12-06. Server stopped. Reported 32 GiB RAM and 4 GiB RTX 3050 Ti Laptop GPU.
- Local Ollama evidence: read-only files under `F:\AI Models\manifests` and `manifests-v2`, 2026-12-06. Service endpoint was unavailable, so active model list and runtime use remain unverified.
- Local ComfyUI evidence: read-only JSONs under `F:\ComfyUI\ComfyUI\user\default\workflows` and files under `F:\ComfyUI\ComfyUI\models`, 2026-12-06. Workflow execution and custom-node availability remain unverified.
- [Ollama GPU support](https://docs.ollama.com/gpu), [Ollama FAQ](https://docs.ollama.com/faq), [Ollama context length](https://docs.ollama.com/context-length), and [Ollama Windows](https://docs.ollama.com/windows), accessed 2026-12-06.
- [ComfyUI startup flags and memory management](https://docs.comfy.org/development/comfyui-server/startup-flags), [ComfyUI model concepts](https://docs.comfy.org/get_started/first_generation), and [ComfyUI project README](https://github.com/Comfy-Org/ComfyUI), accessed 2026-12-06.
- [NVIDIA CUDA unified and system memory](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/understanding-memory.html) and [NVIDIA system-memory fallback](https://nvidia.custhelp.com/app/answers/detail/a_id/5490/kw/monitors%20geforce/related/1), accessed 2026-12-06.
- Research access limits: Parallel, Firecrawl search, SciSpace, Wolfram, and the in-app browser were available. The Scite connector reported that an active paid plan or free trial is required. The Hugging Face model-search connector returned an unavailable-tool error, and no Zotero connector was exposed. No account change or paid access was attempted.
- Stitch export: `C:\Users\Taha\Downloads\stitch_lorethra_storytelling_studio.zip`, including `lorethra_canonical_architecture_screen_manifest.md`, accessed 2026-12-06. Prototype status only.
- [Live MNO RPG Engine](https://perchance.org/mnoengine), visible accessibility tree and settings controls inspected 2026-12-06. Observed UI only, no adventure or media generated.
- Current repository evidence: `PRODUCT.md`, `ARCHITECTURE.md`, `DECISIONS.md`, `docs/PROJECT_STATUS.md`, `docs/ACCEPTANCE_MATRIX.md`, `docs/contracts/MNO_IMPORT.md`, frontend and backend source, and `docs/agents/COMPETITOR_RESEARCH_LOG.md`, accessed 2026-12-06.

## Handoff

This is the baseline and full proposed sequence for the active goal. On 2026-12-06, teller commands and local image command routing were added in source. No runtime tests were run for those slices. Remaining gaps include a validated video workflow/job lifecycle, live provider behavior, and broader novice/continuity acceptance. Reconcile live model/workflow inventory before cleanup or new downloads.
