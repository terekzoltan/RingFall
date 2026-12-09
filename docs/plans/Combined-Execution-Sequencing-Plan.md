# Combined Execution Sequencing Plan

## RF-DEC-E01

**December milestone, 2026-12-08.** PR #8 delivered the Aster result inbox
at `490adec3d9050d20ae5d28204387597c1a816de2`. The Owner selected the next
local consumer trial from main `9d7c835bdc625193ad8c403cee38ae214a3b1baf`.
This standalone milestone sits outside the Wave 4 sequence. Its admission
follows the [scoped overlay](../../ops/PROJECT_OVERLAY.md#december-local-aster-trial).

| Session | Epic(s) | Prerequisite | Assignment and stop |
|---|---|---|---|
| Track B session (`ringfall-a4g`, profile `ringfall.track-b`) | RF-DEC-E01 | **READY.** Independent Meta receipt and verified alternate participant/execution binding are recorded in [State](../../ops/PROJECT_STATE.md#december-milestone). Recheck participant availability before dispatch. | Sole writer for a deterministic DEV ONLY Aster host run through the Python CLI. Track D checks CLI compatibility read-only on the candidate. Independent Meta then reviews that same candidate and records the first product verdict. |

**Product write scope.** Paths below are relative to the repository root.
Track B owns the Core adapter and has the Python contribution for this Epic.

| Area | Permitted paths |
|---|---|
| Core and trusted local host | `src/ringfall-core/Ringfall.Inbox/Program.cs`, `src/ringfall-core/Ringfall.Core/Actions/AsterResultInbox.cs`, and `src/ringfall-core/Ringfall.Core/Actions/AsterLocalSession.cs` |
| Python facade | `src/ringfall-brain/ringfall_brain/aster_inbox.py` and `src/ringfall-brain/ringfall_brain/cli.py` |
| Focused tests and local input | `src/ringfall-core/Ringfall.Core.Tests/AsterResultInboxTests.cs`, `src/ringfall-brain/tests/test_aster_inbox.py`, `src/ringfall-brain/tests/test_cli.py`, and an optional `src/ringfall-brain/examples/aster-local-session.example.json` |
| Consumer instructions | Root `README.md` |

**Consumer trial.** From a normal shell, run the documented Python CLI against
a fresh DEV session with the existing request schemas. Keep this trial separate
from the shipped A1-gated receipt route and preserve `inbox --actor` behavior.

1. Use a fresh ordinary directory as process-scoped `TEMP` and `TMP`, inherited
   by Python and .NET. Check that `opencode` under that isolated root is absent
   before and after the documented run. Leave the user's existing temp data alone.
2. `AsterLocalSession.cs` owns a deterministic Core-side DEV session clock and
   processes submissions against the same session state at ticks 0, 1 and 2.
   Interleave A1 and A2. The trusted session binds issuer and processing tick;
   request claims do not set either. Record each submitted packet's ID, issuer,
   tick and outcome and bind Core-produced results to those values independently
   of delivery order. Three inbox advances, caller-supplied tick labels or reruns
   of the T0 fixture do not count as Core ticks.
3. Use A1 for a successful non-mutating grid-panel dry run and A2 (without tool
   authority) for a genuine Core denial. Validate the actual request with the
   existing Python Draft 2020-12 validator and unchanged request schema before
   passing it to Core. Both schema-valid requests report `schema_validation:
   passed` with a separate Core outcome. A parseable JSON request missing a
   required field reports `failed`, with no Core handling or inbox result.
4. Assert that each issuer reads only its own Core-produced results with the
   expected ID, processing tick and outcome. Wrong-issuer reads and same-session
   replay return no result. Check actor-visible output for hidden-world fields.
5. Track D checks the shipped `inbox --actor` form, receipt ordering and duplicate
   handling with separate controlled fixtures, and reads the new CLI example for
   compatibility. Meta independently checks the exact diff, trial outputs and
   Track D result before its verdict.

Core retains authority for execution decisions, ticks and result routing. The formal A1
proof gate, shared contracts, Collector and external provider trials stay
outside this milestone. General simulation changes beyond the bounded DEV
session adapter also require a scope decision. A required expansion returns
to Meta for formal routing. Stop at the first independent product verdict.

## Historical AWC5 frontier (2026-09-27)

Wave 4 Step 4 A4-G/H are accepted and integrated in `main` at
`cc067ece4f3b699abbec8f7293daabd75a4ec545`, tree
`11baf448b6406ff1c8aa9e0013128b3093d5866d`. Runtime CI `35902437149`
and Contract CI `35902437224` passed on that exact head. The bundled Step 5
Track E INITIAL plan received Meta RED review
`op-d3e5b35a-1509-42ce-8722-d5baadb08916`; Delivery returned
PLAN_REVISION_COMPLETE / IMPLEMENT_BLOCKED in
`op-61a511b1-8848-46c0-95ff-6c2085528b2a`. Owner retained the full hard
gate and authorized the serial prerequisites. Step 5 P1 is locally accepted
and closed at `435fc126013e4b3c02a0925b4ea23e9bc19efcbc` (nine-path
aggregate `6bf530a8e1efda55703de8563b0435f1487baaa0fe8b0697c759aefca8f85fbc`);
Step 6 P2 at `59e2a42c0fbf84e9e1b311f299908e964803cf8a` (six-path
aggregate `652f8abfe1bb140af7dd76ad9660024c964d6e77dfae879207b6fd690815dd45`);
and bundled Step 7 Track E A4-I/A4-J scoped evidence at
`dc4f8fd57514dd6e48c1d871857812532ffe465f` (four-path aggregate
`3df6b3859cbbec6ff48a02f9703157e84de8506259a88ba66ad7b2a318e11048`).
These three commits remain local: branch publication, `main` integration and
integrated-SHA CI are pending. The former Track E INITIAL plan is historically
RED/blocked; Step 8 Wave 4 closeout remains unopened.

## Historical AWC5 frontier (2026-09-09; superseded)

A4-E / Track D is accepted and operationally closed at commit
`9a90c4ed6ccebb88c82c02ffb2e66875f59245e9` after finding-bound Meta
FIX_RECHECK `GREEN`, verification `PASS`, and exact Track D `ACK_ONLY`. Wave 4
Step 4 is the current parallel planning frontier: Track B `A4-G` and Track D
`A4-H cognition side` are target-ready for `/seq-next`. The current private V2
mapping admits Track D but still requires a verified Track B participant before
an A4-G dispatch. No stage auto-advances and no push is inferred.

Publication update: CI repair `74523251c5f2d9e801deb6c93230667b2eead394`
was pushed with A4-E in its ancestry. Runtime CI `34380127987` and Contract CI
`34380128198` passed on that commit. No-push statements in earlier closeout
notes describe those closeout operations only. Owner approved governance
reconciliation and main integration before opening the separate A4-H Epic
branch; verify main CI and the branch/base identity before dispatch.

**Project:** Ringfall  
**Owner:** Meta Coordinator  
**Scope:** Track-level execution ordering for Ringfall FP1 — Aster/Vireo/Black Seam Slice  
**Intent:** turn the Ringfall design canon into an actually executable Meta + Track wave plan  
**Status:** active planning document / v05 controlled runtime-CI activation revision
**Baseline source:** `Ringfall-Implementation-Wave-Plan-v01.md`  
**Expected location:** `docs/plans/Combined-Execution-Sequencing-Plan.md`  

**v05 revision note:** This version preserves the accepted CI15-D slot map and records the Owner-authorized, post-closeout activation of only `core-dotnet-ci` and `brain-python-ci` as the separate Track E `CI15-G` lifecycle. Contract CI remains intact; Unity, scenario/replay, provider, coverage-threshold, formal-solver, OpenCode/FAL, secret, and artifact-upload scope stays closed.

**v04 revision note:** This version preserves the v03 controlled side-lane structure and integrates the approved Refinery direction as bounded formal intervention gates. Refinery is not a full-world model and is not part of Wave 1.5 contract CI; it becomes a family-by-family safety gate starting with Aster L1 tool/work-order proposals.

---

## 1. Why this document exists

The Ringfall design canon defines a large, layered, LLM-heavy civilization simulation.  
This document defines the **execution order**.

It answers:

- what starts first
- what can run in parallel
- what must wait
- which track owns what
- which artifacts must exist before the next wave opens
- what gates close each wave
- which review/eval evidence is required
- how the project grows from **planning canon** → **headless core** → **LLM verticals** → **FP1 canonical build** → **Unity observer** → **remote/demo readiness**

This is the central sequencing reference for:

- Ringfall Meta Coordinator session
- Track A/B/C/D/E implementation sessions
- review and gate sessions
- future FAL target-project coordination
- sprint kickoff and fork/merge handoffs

This document is intentionally more operational than the design docs.  
If a track asks “what do I do next?”, this plan should give the first answer.

---

## 2. Planning stance

Ringfall is intentionally ambitious, but implementation must remain staged.

The execution stance is:

```text
architecture may be huge
implementation must prove verticals
```

Ringfall is not built by starting with the full world, full UI, or full model policy.  
It is built by proving narrow verticals that preserve the whole architecture.

The execution ladder is:

1. **Canon and skeleton** — docs, repo, contracts, artifact shape
2. **Headless truth** — deterministic sim core and no-LLM state transitions
3. **Cognition boundary** — brain emits typed packets, never truth
4. **Formal intervention safety** — named Refinery families check bounded candidate facts before runtime apply
5. **First L1 vertical** — Aster Heat Alarm proves LLM minds / deterministic hands
6. **Memory and replay** — beliefs, rumors, visibility, and hard gates
7. **L2 institutions** — real control rooms and withholding
8. **L3 doctrine** — council, Charter, emergency powers
9. **Cross-institution FP1** — Morrow, Ration, House, public narrative
10. **Canonical hardening** — replay/eval/cost/regression
11. **Unity observer** — visual legibility from artifacts
12. **Remote/demo readiness** — safe curated package

The sequencing rule is:

> Generality is allowed in design, but must be earned in implementation.

---

## 3. Status markers and gate language

### Epic status markers

- `⬜` = not started
- `🔄` = in progress
- `✅` = completed and accepted
- `⏸` = intentionally paused
- `🚫` = blocked by unmet prerequisite, design conflict, or external dependency

### Execution-step status markers

Execution steps use the same markers as epics:

- `⬜` = no row in the step has started
- `🔄` = at least one row is in progress and step is not complete
- `✅` = all required rows complete and accepted
- `⏸` = paused by Meta
- `🚫` = blocked by unmet prerequisite or guardrail breach

### Gate language

- `NOT READY` = prerequisite is not accepted; the track must not implement the blocked item
- `READY` = prerequisites are accepted; track may begin
- `HANDOFF READY` = producing track explicitly provides contract/artifact usable by consumer track
- `VERIFY FIRST` = implementation may exist, but dependent work waits for smoke/schema/replay verification
- `FORMAL READY` = a named bounded intervention family has fixtures, Refinery model evidence, bridge/core differential checks, and no unsupported silent accepts
- `CANONICAL READY` = artifact-backed, hard-gate checked, and acceptable for canonical evidence
- `DEV ONLY` = usable for local/dev experimentation but not canonical evidence

### Acceptance vocabulary

- `acceptance gate` = local criteria for epic are met
- `smoke gate` = minimal runnable path passes
- `contract gate` = schemas/examples/consumers agree
- `artifact gate` = required manifest/traces/diffs/cost/eval exist
- `replay gate` = artifact or deterministic replay works
- `formal intervention gate` = a bounded Refinery family checks candidate facts for a named intervention surface; it is not a full-world correctness claim
- `wave gate` = mandatory epics complete and risks documented
- `canonical gate` = hard evals pass and run mode is canonical

### Ownership vs execution assignment

- `Owner` = accountable track for result and closeout
- `Execution assignment` = concrete order where multiple tracks touch one scope
- If an epic is co-owned, the sprint must define track order
- No multi-owner epic may remain without execution assignment

### Session labels used in execution tables

- `Meta Coordinator session` = planning, sequencing, review, gate, source-of-truth
- `Track A session` = Unity / client / observer / UX / visualization
- `Track B session` = C# core / contracts / schemas / state / validation
- `Track C session` = agent roles / prompts / memory / beliefs / L1/L2/L3 semantics
- `Track D session` = provider/runtime / OpenRouter / model policy / cost / brain service
- `Track E session` = eval / replay / artifact validation / cost / quality
- `Scenario/Analyst session` = optional later cascade/scenario/cost analysis

### Canonical execution-table protocol

Execution tables are the chronological contract for Meta and Track sessions. They must be unambiguous enough that a new session can tell what starts next, what may run in parallel, and what must wait.

Execution rules:

- one execution-table row equals one concrete session assignment; that assignment may cover one or more epics, or one named gate;
- unless a row is explicitly labeled `planning-only`, `docs-only`, `review-only`, or a named gate, an epic row represents the epic's complete governed workflow lifecycle: Track `/seq-next` -> one Meta `/terv-review` -> Track `/terv-review-utan` -> Track `/implement` -> Meta `/step-review` -> selected external review -> Meta final synthesis -> Track `/step-review-utan` -> bounded review-fix cycles -> accepted closeout;
- planning, implementation, review, and review-fix are lifecycle phases inside that epic row, not separate execution rows by default;
- an epic row changes from `⬜` to `🔄` when its `/seq-next` lifecycle starts and becomes `✅` only after its required final acceptance and closeout gates pass; a completed plan alone does not complete the row;
- Meta review and external review remain independently owned gates inside the lifecycle; including them in the row's completion contract does not transfer Meta or reviewer ownership to the Track session;
- do not append `planning` or `implementation` to an epic ID in the `Epic(s)` cell merely to describe its current lifecycle phase; record the current phase in `Notes` or the operational state/evidence surface instead;
- multiple epic IDs may share one `Epic(s)` cell when one session can complete them as a coherent assignment;
- a closeout, review fan-in, or wave-gate decision is also a single row, not bundled with implementation epics;
- a numbered step is a chronological barrier: all rows in step N must be startable from the same accepted prerequisite frontier;
- multiple rows inside the same numbered step mean explicit parallelism;
- rows inside the same numbered step must use distinct `Session` labels;
- rows inside the same numbered step must not depend on another row in that same step;
- if one row needs another row's artifact, review, hygiene check, or gate result, put it in a later numbered step;
- when the same session owns multiple epics, Meta must always offer separate rows/steps as an optional clarity or risk-reduction choice, but bundling is allowed and the split is not mandatory;
- bundled epics in one row are one session assignment, not same-session parallelism; the session may execute them in the order stated in the row notes;
- notes for a bundled row must state any internal dependency or required order that matters to acceptance;
- older bundled rows do not require normalization solely because they contain multiple epics; Meta revises them only when ordering, ownership, or prerequisites are ambiguous.

Good patterns:

```text
Step N
| Track B session | C2-A | Wave 1.5 ✅ | Build core shell. |
| Track E session | E2-A | Wave 1.5 ✅ | Prepare independent verification fixture. |
```

The two rows above may run in parallel only because they are different sessions and neither row waits for the other.

```text
Step N
| Track E session | CI15-B | CI15-A ✅ | Add contract CI workflow. |

Step N+1
| Track E session | CI15-C | CI15-B ✅ | Add hygiene/leak guard for that workflow. |
```

The two rows above are separate steps because the same session owns both epics and the second should inspect the first workflow artifact.

An allowed bundled alternative, when one session can own the whole coherent assignment, is:

```text
| Track E session | CI15-B, CI15-C | CI15-A ✅ | Add the workflow, then add its hygiene guard; accept both together. |
```

Meta must offer the split form during planning, but the owning session may keep this bundled form. Bundling is a problem only when the row leaves ownership, prerequisites, internal order, or acceptance ambiguous; in that case Meta should recommend a split and ask rather than infer.

### Optional Parallel Side-Lane rule

v03 introduces **Optional Parallel Side-Lanes**.

These are not required numbered steps. They are explicitly marked work lanes that may run while the main step proceeds, if Meta has spare session capacity and the prerequisite state is stable.

A side-lane is allowed only when it:

- does not block the main numbered step,
- does not require another row in the same step to finish first,
- does not modify shared contracts without Meta approval,
- can return a clean `FORK MERGE` brief,
- has a clear artifact or draft output,
- and can be abandoned without invalidating the main wave.

Side-lane outputs are not automatically absorbed. The Meta Coordinator must review them and decide whether they become:

```text
accepted into main path
deferred to later wave
kept as reference only
discarded
```

Recommended side-lane notation:

```text
OSL-W<Wave>-<Letter>
```

Example:

```text
OSL-W2-A — Track D brain skeleton scaffold while Track B builds deterministic core.
```

Side-lanes are especially useful for:

- Track A artifact-loader scaffolding,
- Track D provider/runtime skeletons,
- Track E eval fixtures and validators,
- Track C role cards or prompt-law drafts,
- later Track E review forks,
- later Track A UI forks.

Side-lanes are risky when they touch:

- shared schemas,
- source-of-truth docs,
- canonical state semantics,
- model policy locks,
- hidden/visible boundaries,
- or FP1 scope.

If uncertain, do not start a side-lane. Ask Meta to sequence it as a numbered step.

---



## 4. Global sequencing axioms

### Axiom 1 — Track B is the ground

Track B owns the deterministic core, contracts, state, action validation, state diffs, snapshots, and replay foundation.

If there is a dispute about `WorldState`, packet schemas, action validation, or state-diff truth, **Track B wins by default** until Meta decides otherwise.

### Axiom 2 — Track D and C are productive after contracts, not before them

Track C may draft role semantics and prompts early.  
Track D may scaffold model/provider runtime early.  
But neither may lock production behavior before Track B publishes the required schemas and artifact shapes.

### Axiom 3 — Track E starts early because Ringfall can self-delude easily

Eval/replay is not a late QA layer.  
The earlier the system becomes LLM-heavy, the more Track E matters.

### Axiom 4 — Track A consumes artifacts, not fantasies

Unity observer can scaffold early, but it must consume versioned artifacts, not invented state.

### Axiom 5 — FP1 verticals beat broad feature surfaces

Whenever there is a conflict between “more systems” and “make Aster/Vireo/Black Seam verticals real,” choose the vertical.

### Axiom 6 — Hidden truth separation is a hard invariant

No implementation shortcut may leak hidden truth to L1/L2/L3/public contexts incorrectly.

### Axiom 7 — Cost is designed, not discovered accidentally

Every model call should eventually produce cost and trace artifacts.  
No model-policy drift without evidence.

### Axiom 8 — FAL is future leverage, not a prerequisite

Ringfall should become a strong FAL target-project.  
But Ringfall must run independently.

---

## 5. Dependency logic in execution form

### Canonical dependency tree

```text
Track B — contracts/core/artifacts
├── Track D — provider/runtime brain
├── Track C — agent semantics/memory/prompts
├── Track E — eval/replay/cost/quality
└── Track A — Unity observer/client
```

### Operational interpretation

- **Track B** starts first and remains shared-boundary authority.
- **Track D** can scaffold configs/mock provider after schemas exist.
- **Track C** can draft role cards, but production outputs must match schemas.
- **Track E** can draft evals after schemas and must validate every vertical.
- **Track A** can start artifact-loader UI after manifest/event schemas stabilize.

### Practical unlocked order

```text
Wave 0: Meta + B first
Wave 1: B/E first, C/D/A review
Wave 2: B core
Wave 3: D/C brain path
Wave 4: B/C/D/E Aster vertical
Wave 5: C/E/B memory/replay/eval
Wave 6: C/B/D/E L2
Wave 7: C/B/D/E L3
Wave 8: all tracks cross-institution
Wave 9: E/Meta hardening
Wave 10: A observer
Wave 11: D/E/Meta remote/demo
```

---

## 6. Merge-risk zones

| Zone | Main risk | Why sequencing matters | Mitigation |
|---|---|---|---|
| MR-1 | Packet schema churn | C/D/E/A all consume packet shapes | Wave 1 contract gate before production consumers |
| MR-2 | Run manifest / artifact layout drift | Unity, replay, batch and review depend on it | Track B/E own schemas; A consumes only versioned artifacts |
| MR-3 | Core-brain boundary erosion | Brain may accidentally own truth | Track B validates all execution-impacting packets |
| MR-4 | Hidden truth leak via context builder | L1/L2/L3 collapse into omniscience | Track C/E hidden leak eval before canonical gate |
| MR-5 | Cost/model-policy drift | Always-on roster can silently become expensive | Track D/E cost traces and lane summaries |
| MR-6 | Unity truth ownership | Pretty UI may invent or simplify truth | Track A artifact-only rule; Truth View labels |
| MR-7 | L2 behavior collapse | Institutions become bland summaries or cartoon villains | Track C role/eval review; withholding and bias fields |
| MR-8 | L3 micromanagement | Council bypasses L1/L2 | L3 packet schema + authority eval |
| MR-9 | Memory contamination | rumor/belief/official line becomes fact | Claim taxonomy and memory evals |
| MR-10 | FP1 scope creep | Too many new systems before verticals prove | Meta guardrail and Risk Register |
| MR-11 | Formal-model false assurance | Refinery model drifts from Core or silently treats unsupported surfaces as valid | bounded family ids, no-overclaim matrix, differential harness vs Core validator |

---

## 7. Wave turn-gate protocol

These rules are mandatory.

1. Before starting a wave or sprint, the active session reads:
   - `docs/ops/Ringfall-Design-Canon-and-Decision-Log-v01.md`
   - `docs/ops/Ringfall-Meta-Coordinator-Handoff-Brief-v01.md`
   - `docs/plans/Combined-Execution-Sequencing-Plan.md`
   - specific subsystem docs referenced by the sprint

2. If prerequisites are not accepted, the track reports:
   - `NOT READY`
   - blocking prerequisite
   - allowed fallback work, if any

3. If prerequisites are met, the track reports:
   - `READY`
   - epic ids
   - expected touched files/areas
   - tests/evals/artifacts it will produce

4. When implementation begins:
   - epic status changes `⬜ -> 🔄`

5. When implementation is locally complete:
   - run local acceptance gate
   - if shared contract/artifact changed, request cross-track verification
   - only then mark `✅`

6. A consuming track must not silently adapt to a broken producer contract.
   - schema mismatch requires Meta-visible note
   - contract changes require affected-track list

7. Any shared schema change requires:
   - schema version note
   - valid/invalid example update
   - affected tracks listed
   - replay/eval impact noted

8. A wave is not complete until all mandatory epics are `✅` and risks are documented.

9. Public/demo packaging is never implied by implementation completion.

10. Canonical evidence requires artifacts.

---

## 8. Execution philosophy by wave

### Wave 0 — Repo/doc skeleton

Create the control surface and source-of-truth layout.

### Wave 1 — Contracts and artifact spine

Define the language all tracks speak.

### Wave 1.5 — Contract CI readiness

Protect the accepted Wave 1 contract/schema spine with a narrow CI gate before runtime implementation grows.

### Wave 2 — Deterministic core

Prove the world exists without LLMs.

### Wave 3 — Brain/model path

Prove cognition emits packets, not truth.

Formal-gate prep: output must be packet/candidate-fact shaped so later Refinery gates can consume it without trusting free-form prose.

### Wave 4 — L1 Aster vertical

Prove LLM minds / deterministic hands through the first bounded formal intervention family: Aster L1 tool/work-order proposals.

### Wave 5 — Memory/replay/eval hard gates

Prove the system can remember and replay safely, with memory/visibility formal-gate expansion if the Aster family has stabilized.

### Wave 6 — L2 institutions

Prove the middle layer is an actual institutional layer.

### Wave 7 — L3 council/doctrine

Prove macro governance without micromanagement.

Formal-gate expectation: L3 doctrine/emergency checks must remain macro-only and must not become a full governance/world model.

### Wave 8 — Cross-institution scenarios

Prove Ringfall is a coupled civilization sim, not isolated demos.

### Wave 9 — Canonical hardening

Prove FP1 headless is trustworthy.

### Wave 10 — Unity observer

Make the simulation legible and watchable.

### Wave 11 — Remote/demo readiness

Prepare practical larger runs and curated evidence-backed demos.

---

# 9. Detailed wave plan

---

## Wave 0 — Repo/doc skeleton and source-of-truth import

**Wave goal:** Create the Ringfall monorepo skeleton, canonical documentation layout, and initial coordination surface before any simulation logic is implemented.

**Primary value:** Make the future implementation track-safe: docs in correct folders, top-level repo shape present, generated data gitignored, and Wave 1 contracts unblocked.

**Primary owner(s):** Meta Coordinator + Track B

**Secondary support:** Track A/C/D/E review after skeleton exists

### Mandatory outputs
- ✅ top-level monorepo skeleton exists
- ✅ canonical docs imported into `docs/design`, `docs/ops`, `docs/plans`, `docs/creative`
- ✅ initial README states Ringfall identity, FP1 scope, and architecture stance
- ✅ `.gitignore` excludes generated runs, caches, secrets, local configs
- ✅ example config files exist without secrets

### Sprint breakdown

#### Sprint W0-S1 — Monorepo skeleton

**Owner priority:** Meta + Track B

Epics:
- ✅ **R0-A** Create top-level repo folders — **Owner: Meta/Track B**
- ✅ **R0-B** Create `.gitignore` and generated-data exclusions — **Owner: Track B**
- ✅ **R0-C** Create docs subfolders and placeholder indexes — **Owner: Meta**

Step 1 verification note, 2026-06-13:
- Meta verified the repo skeleton in verification-only mode because the folders were already present.
- Required top-level folders exist: `docs/`, `src/`, `client/`, `configs/`, `scenarios/`, `data/`, `tests/`, `tools/`, `infra/`.
- Required docs subfolders exist: `docs/design/`, `docs/ops/`, `docs/plans/`, `docs/creative/`.
- No premature implementation was found: no C# solution/projects, no Python brain project, no Unity project, no model/provider code.
- Secrets scan reported zero findings for the tracked/public skeleton surface.
- Gate result: **PASS WITH WARNINGS**. Step 2 may begin.
- Warnings carried forward: `.gitignore` has a pending local change for `.opencode-router/`; root-level `ops/` is untracked and outside the planned top-level layout; canonical Ringfall docs are present locally but ignored by git and must be handled by Step 2 import/tracking policy.

#### Sprint W0-S2 — Canonical doc import

**Owner priority:** Meta

Epics:
- ✅ **R0-D** Copy all 18 canonical docs into correct folders — **Owner: Meta**
- ✅ **R0-E** Remove/ignore duplicate `Ringfall-State-and-Observation-Model-v01 (1).md` — **Owner: Meta**
- ✅ **R0-F** Verify source-of-truth order and doc paths — **Owner: Meta**

Step 2 Meta verification note, 2026-06-13:
- Meta verified R0-D/R0-E/R0-F in verification-only mode.
- Canonical docs are physically present in the expected layout: `docs/design/`, `docs/ops/`, `docs/plans/`, and `docs/creative/`.
- Present canonical set includes the Design Canon, Meta Handoff, Implementation Wave Plan, Risk Register, World Bible, First Playable Slice, Architecture Plan, Unity UX, and the subsystem design docs.
- Duplicate `Ringfall-State-and-Observation-Model-v01 (1).md` was not found; only `docs/design/Ringfall-State-and-Observation-Model-v01.md` is present.
- Source-of-truth paths match the current canon and handoff docs.
- Current tracking policy: canonical Ringfall docs remain local/ignored by `.gitignore`; this is accepted for this Step 2 verification but remains a Meta-owned policy decision before public/export work.

#### Sprint W0-S3 — Initial README and configs

**Owner priority:** Meta + Track B/D

Epics:
- ✅ **R0-G** Write initial project README — **Owner: Meta**
- ✅ **R0-H** Add `configs/*.example.yaml` files — **Owner: Track D**
- ✅ **R0-I** Add `data/.gitkeep` and local override convention — **Owner: Track B**

### Execution Steps

**✅ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | R0-A, R0-C | none | Verified existing top-level skeleton and docs layout; no code logic present. PASS WITH WARNINGS on 2026-06-13. |

**✅ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | R0-B, R0-I | R0-A ✅ | Completed. `.gitignore` covers `.opencode/`, `.opencode-router/`, `.swarm/`, `kontext/`, generated run artifacts, caches, secrets and local config overrides. `data/README.md` documents generated-data conventions. |
| Meta Coordinator session | R0-D, R0-E, R0-F | docs folders exist | Verified. Canonical docs are present in expected folders; duplicate state doc absent; source-of-truth paths match canon. |

Step 2 handoff notes:
- Treat Step 1 as accepted with warnings, not as a reason to rebuild the skeleton.
- Canonical Ringfall docs currently remain ignored/local; this is acceptable for Step 2 verification but remains a Meta-owned policy decision before public/export work.
- Root-level `ops/` runbook was routed into ignored `.swarm/runbooks/`; no tracked `ops/` folder remains.
- `configs/provider.example.yaml` is still absent and belongs to Wave 0 config completion, not Step 1 acceptance.

Step 2 gate result, 2026-06-13: **PASS WITH WARNINGS**. Step 3 may begin after commit if desired. Remaining carry-forward warning after R0-G: `configs/provider.example.yaml` remains Track D/R0-H. Resolved by R0-H on 2026-06-14.

R0-G completion note, 2026-06-14:
- README now states Ringfall identity, FP1 Aster/Vireo/Black Seam scope, headless/artifact-first architecture stance, core/brain/contracts/client/batch boundaries, guardrails, and current non-goals.
- No simulation, model provider, config, Unity, or contract implementation was added.
- R0-H remained open at this point for example config files.

R0-H completion note, 2026-06-14:
- `configs/model-policy.example.yaml`, `configs/provider.example.yaml`, and `configs/runtime.example.yaml` are present as example-only config files.
- Example defaults are mock-first: `default_provider: mock`, `openrouter.enabled: false`, and `allow_real_provider_calls: false`.
- No API keys or real provider credentials are present; provider auth is documented only through `api_key_env: OPENROUTER_API_KEY`.
- The model policy example reflects the current lane decision: use free OpenRouter models first where reliable, require `deepseek/deepseek-v4-flash` as the low-cost paid fallback, and keep helper-only small models out of authoritative decisions unless explicitly gated.

**✅ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | R0-G | R0-D/F ✅ | Completed. README states identity/scope/architecture and non-goals. |
| Track D session | R0-H | R0-A ✅ | Completed. Example configs only; no API keys or real provider wiring. |

**✅ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | Wave 0 closeout | R0-A..R0-I ✅ | Completed. Wave 0 repo skeleton, docs, README, generated-data policy, and example configs are in place. |

Wave 0 closeout note, 2026-06-14:
- All Wave 0 epics R0-A through R0-I are complete.
- Repo remains bootstrap-only: no C#/.NET solution, Python brain service, Unity project, JSON Schema implementation, model provider implementation, or simulation logic was introduced.
- Verification evidence: YAML lint passed for all three config examples; config secrets scan found zero findings; diff whitespace check passed with only CRLF normalization warnings.
- Wave 1 may start after this closeout commit, subject to Meta coordination and the canonical-doc tracking/export policy remaining explicit.

Wave 0 gate result, 2026-06-14: **PASS**.
### Optional parallel side-lanes

No implementation side-lane is recommended in Wave 0.

Allowed only as light review/reference:
- **OSL-W0-A — Track A/C/D/E doc orientation review**
  - may read the Handoff, Design Canon, Architecture Plan and this Combined Plan
  - may report path/doc issues
  - must not edit shared docs or create implementation artifacts

Reason: Wave 0 is small and source-of-truth sensitive. More parallelism would create coordination overhead without meaningful acceleration.

### Wave gate

Wave 0 passes when the repo skeleton exists, docs are placed correctly, generated data/secrets are excluded, and no implementation work has started prematurely.

### Hold conditions
- canonical docs missing or misplaced
- duplicate state doc copied as canon
- secrets committed
- simulation/model/Unity work started before skeleton closeout

---

## Wave 1 — Contracts and artifact spine

**Wave goal:** Create the canonical JSON Schema contract surface and minimum artifact bundle shape that all implementation tracks consume.

**Primary value:** Prevent downstream track chaos by locking the basic packet, trace, memory, cost, eval, and manifest shapes before runtime behavior grows.

**Primary owner(s):** Track B + Track E

**Secondary support:** Track C/D/A review against schemas

### Mandatory outputs
- ✅ `src/ringfall-contracts/schemas/` exists
- ✅ minimum packet schemas exist
- ✅ minimum trace/artifact schemas exist
- ✅ valid/invalid schema examples exist
- ✅ schema validation tool exists
- ✅ contract review notes from C/D/E/A are recorded

### Sprint breakdown

#### Sprint W1-S1 — Contract layout and schema skeleton

**Owner priority:** Track B

Epics:
- ✅ **C1-A** Create schema folder structure — **Owner: Track B**
- ✅ **C1-B** Create versioning/readme notes — **Owner: Track B**

W1-S1 closeout note, 2026-06-14:
- Track B created the approved `src/ringfall-contracts/` layout, schema group folders, and versioning/readme notes only.
- No `*.schema.json` files, schema bodies, examples, validation tools, runtime code, configs, scenarios, Unity work, provider/model calls, or simulation logic were added.
- Step review verdict: GREEN. C1-A/C1-B are accepted as the Wave 1 contract layout baseline.
- C1-C/C1-D remain the next schema definition step; Track C/D/E/A are not activated until their prerequisite schema drafts exist.

#### Sprint W1-S2 — Core packet schemas

**Owner priority:** Track B + Track C

Epics:
- ✅ **C1-C** AvatarPulsePacket / SceneActionPacket — **Owner: Track B/C**
- ✅ **C1-D** WorkOrderRequest / ToolActionRequest / ExecutionResult — **Owner: Track B**
- ✅ **C1-E** InstitutionBrief/Order and CouncilDoctrinePacket — **Owner: Track B/C**

W1-S2 closeout note, 2026-06-14:
- Track B added five Draft 2020-12 packet schema drafts under `src/ringfall-contracts/schemas/packets/`: `AvatarPulsePacket`, `SceneActionPacket`, `WorkOrderRequest`, `ToolActionRequest`, and `ExecutionResult`.
- Step review plus Swarm review found under-constrained action/result/work-order shapes; Track B fixed those before commit with action-type conditionals, work-order target requirements, hidden-effect required fields, and observable summary requirements.
- No C1-E institution/council schemas, examples, validation tooling, runtime code, configs, scenarios, Unity work, provider/model calls, or simulation logic were added.
- C1-I/C1-J must later include invalid fixtures for packet constants, action conditionals, work-order targeting, hidden-effect completeness, malformed IDs/refs, invalid enums, and numeric bounds.
- W1-S3/C1-E was the next gated target after W1-S2 and is now accepted.

W1-S3 closeout note, 2026-06-14:
- Track C added `docs/plans/W1-S3-C1-E-Track-C-Packet-Usability-Review.md` as the packet-usability review and handoff artifact.
- Track B added three Draft 2020-12 packet schema drafts under `src/ringfall-contracts/schemas/packets/`: `InstitutionBrief`, `InstitutionOrder`, and `CouncilDoctrinePacket`.
- Step review plus Swarm review found a withholding traceability gap in `InstitutionBrief`; Track B fixed it before commit with a conditional `withholding_record_refs` requirement when `withheld_items_count >= 1`.
- Semantic validation debt for recommended-order traceability, macro-order policy-level constraints, and emergency-measure bounded duration/sunset constraints is routed to C1-I/C1-J invalid fixtures.
- No examples, validation tooling, runtime code, configs, scenarios, Unity work, provider/model calls, trace schemas, memory schemas, eval schemas, or simulation logic were added.
- W1-S4/C1-F,C1-G was the next gated target after W1-S3 and is now accepted.

W1-S4 closeout note, 2026-06-15:
- Track B added six Draft 2020-12 schema drafts under `src/ringfall-contracts/schemas/`: `RunManifest`, `CognitionTrace`, `ActionTrace`, `StateDiff`, `ClaimRecord`, and `MemoryUpdate`.
- Step review plus Swarm review found a canonical claim taxonomy drift in `ClaimRecord`; Track B fixed it before commit by aligning `claim_type` with the memory canon and removing non-canon `order_context`.
- Semantic validation debt for quarantined memory updates, field-specific trace ref integrity, action validation/execution-status consistency, state path/visibility consistency, and run track uniqueness/role constraints is routed to C1-I/C1-J invalid fixture and validation-tooling work.
- No examples, validation tooling, runtime code, configs, scenarios, Unity work, provider/model calls, cost schemas, eval schemas, or simulation logic were added.
- W1-S5/C1-H was the next gated target after W1-S4 and is now accepted.

W1-S5 closeout note, 2026-06-15:
- Track D added the Draft 2020-12 `CostEvent` schema under `src/ringfall-contracts/schemas/traces/cost-event.schema.json` for cost/model/provider evidence.
- Track E added the Draft 2020-12 `EvalSummary` schema under `src/ringfall-contracts/schemas/eval/eval-summary.schema.json` for replay/eval summary evidence.
- Step review plus Swarm review found a shared README inventory drift after split-lane implementation; Track E reconciled `src/ringfall-contracts/schemas/README.md` to document both C1-H lanes before commit.
- Semantic validation debt for CostEvent fallback/cost consistency, EvalSummary gate/count consistency, source-ref vocabulary integrity, and held-run gate reasons is routed to C1-I/C1-J fixture and validation-tooling work.
- No examples, validation tooling, runtime code, configs, scenarios, Unity work, provider/model calls, runtime cost collection, eval runner code, or simulation logic were added.
- W1-S6/C1-I,C1-J was the next gated target after W1-S5 and is now accepted.

W1-S6 closeout note, 2026-06-17:
- Track E added manifest-backed valid/invalid contract fixtures under `src/ringfall-contracts/examples/`, with exactly one valid fixture per current schema and targeted invalid fixtures for routed W1 validation debt.
- Track E added `tools/schema_check.py` plus `requirements-dev.txt` for dev-only Draft 2020-12 schema and fixture validation.
- Step review found a CostEvent semantic overlap in `fallback-missing-reason.json`; Track E fixed the fixture and hardened `tools/schema_check.py` so semantic invalid fixtures fail on missing or extra semantic reason codes.
- Shared contract docs now distinguish W1-S6 static fixture/tool coverage from deferred runtime/artifact-context validation debt and route residual semantic review to W1-S7/C1-K plus later runtime/artifact validation gates.
- No schema body edits, runtime code, provider/model behavior, Unity work, scenarios, generated artifacts, eval runner code, runtime cost collection, or simulation logic were added.
- W1-S7/C1-K is the next gated target for cross-track contract handoff review.

W1-S7 closeout note, 2026-06-18:
- Meta published `docs/plans/W1-S7-C1-K-Contract-Handoff-Review-Packet.md` as the shared C1-K review packet and final handoff synthesis.
- Required parallel reviews completed: Track B returned low-risk routed concerns, Track D approved, and Track E approved.
- Optional parallel reviews completed: Track C approved with routed memory-example breadth concerns, and Track A approved with routed future loader-bundle concerns.
- All accepted C1-K concerns are routed to named owners and future gates; no Track returned a blocking finding.
- Wave 1 contract handoff is accepted for Wave 2/3 planning without adding runtime code, provider/model behavior, Unity work, scenarios, generated artifacts, eval runner code, runtime cost collection, or simulation logic.

Post-W1 pre-Wave-2 cleanup note:
- Track B resolved the C1-K `ref_type` checker-scope concern by scoping `tools/schema_check.py` source-ref vocabulary validation to known reference structures instead of arbitrary objects with `ref_type`.
- Wave 1 remains closed and accepted; this cleanup hardens handoff quality before Wave 2 and does not approve runtime/provider/model/Unity/scenario/eval-runner/simulation work.
- Remaining C1-K routes stay active: Track C positive memory examples, Track A connected artifact bundle graph, Track D real CostEvent provider evidence reconciliation, and Track E EvalEvent/eval-runner decision.

#### Sprint W1-S3 — Trace, memory, cost, eval schemas

**Owner priority:** Track B + Track E + Track D

Epics:
- ✅ **C1-F** RunManifest / CognitionTrace / ActionTrace — **Owner: Track B/E**
- ✅ **C1-G** StateDiff / MemoryUpdate / ClaimRecord — **Owner: Track B/C/E**
- ✅ **C1-H** CostEvent / EvalSummary schemas — **Owner: Track D/E**

#### Sprint W1-S4 — Examples and validation tool

**Owner priority:** Track E + Track B

Epics:
- ✅ **C1-I** Valid/invalid examples — **Owner: Track E/B**
- ✅ **C1-J** `tools/schema_check.py` — **Owner: Track E**
- ✅ **C1-K** Cross-track contract review — **Owner: Meta + all tracks**

### Execution Steps

**✅ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | C1-A, C1-B | Wave 0 ✅ | Complete: contract home and versioning/readme notes created without packet details. |

**✅ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | C1-C, C1-D | C1-A/B ✅ | Complete: five core packet schema drafts accepted after review fixes. |

**✅ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C session | review L1/action packet draft | Step 2 packet draft accepted by Track B | Complete: packet usability review/handoff artifact added. |
| Track B session | C1-E | C1-C/D ✅ | Complete: institution/council packet schema drafts accepted after review fix. |

**✅ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | C1-F, C1-G | C1-C/D/E ✅ | Complete: six trace/state/memory schema drafts accepted after review fix. |

**✅ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | C1-H cost-event side | C1-F/G draft accepted | Complete: CostEvent schema accepted after shared README reconciliation. |
| Track E session | C1-H eval-summary side | C1-F/G draft accepted | Complete: EvalSummary schema accepted after shared README reconciliation. |

**✅ Step 6**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | C1-I, C1-J | schemas exist and C1-H reviewed ✅ | Complete: fixtures and validation tool accepted after semantic-isolation review fix. |

**✅ Step 7**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | C1-K + Wave 1 gate | schema check passes | Complete: contract handoff accepted for Wave 2/3 planning with routed concerns. |
### Optional parallel side-lanes

These may run after the relevant schema draft exists.

- **OSL-W1-A — Track A artifact-loader assumptions draft**
  - prereq: `run-manifest` and `event_log` schema draft exists
  - output: short note on what Unity artifact loader will need
  - must not modify schemas

- **OSL-W1-B — Track C role/prompt schema usability review**
  - prereq: L1/action packet schema draft exists
  - output: role/prompt usability findings
  - must not fork packet formats

- **OSL-W1-C — Track D model-policy/cost-event review**
  - prereq: `cost-event` and `cognition-trace` schemas exist
  - output: provider/runtime field sufficiency notes
  - must not add provider-specific behavior to core contracts without Track B/Meta approval

- **OSL-W1-D — Track E eval fixture planning**
  - prereq: eval summary schema draft exists
  - output: list of first invalid examples needed for E0/E1/E2 checks
  - can be absorbed in Step 6

### Wave gate

Wave 1 passes when minimum schemas and examples validate, and downstream tracks can implement against a documented artifact surface.

### Hold conditions
- packet schema allows direct world mutation
- trace/cost/memory source refs absent
- schema examples fail
- cost/model fields contradict the free-first plus `deepseek/deepseek-v4-flash` fallback policy
- Track C/D/E/A reject handoff as unusable

---

## Wave 1.5 — Contract CI readiness

**Wave goal:** Add the first official Ringfall CI spine around the accepted Wave 1 contract/schema validator, without opening runtime, provider, Unity, scenario, or simulation implementation.

**Primary value:** Make the contract layer mechanically protected before Wave 2 deterministic core work starts, so later runtime implementation does not inherit a fragile or manually-only schema gate.

**Primary owner(s):** Meta Coordinator + Track E

**Secondary support:** Track B for contract/tooling compatibility; Track D/A/C review only if CI scope touches their future surfaces.

### Mandatory outputs
- ✅ CI readiness contract for the current Ringfall skeleton (`docs/plans/Wave-1.5-CI15-A-CI-Readiness-Contract.md`)
- ✅ GitHub Actions contract CI that runs `python tools/schema_check.py` (`.github/workflows/contract-ci.yml`)
- ✅ hygiene/leak boundary guard and durable proof coverage for CI artifacts and ignored private/local state
- ✅ future runtime CI slot map for C# core, Python brain, Unity client, and scenario replay
- ✅ future formal-intervention CI slot map for Refinery families, kept inactive until a named family has fixtures and a differential harness
- ✅ coverage policy kept report-only/later until runtime modules and test corpus exist

### Sprint breakdown

#### Sprint W1.5-S1 — Contract CI scope and workflow

**Owner priority:** Meta + Track E

Epics:
- ✅ **CI15-A** CI readiness contract — **Owner: Meta/Track E**
- ✅ **CI15-B** GitHub Actions contract CI — **Owner: Track E**
- ✅ **CI15-C** CI hygiene/leak guard — **Owner: Track E/Meta**

#### Sprint W1.5-S2 — Future CI policy slots

**Owner priority:** Meta + Track E

Epics:
- ✅ **CI15-D** Future runtime CI slot map — **Owner: Meta**
- ✅ **CI15-F** Future formal-intervention CI slot map — **Owner: Meta/Track E**
- ✅ **CI15-E** Coverage policy later/report-only — **Owner: Track E**

### Execution Steps

**✅ Step 1 — Scope lock and local verify contract**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | CI15-A | Wave 1 ✅ | Completed in `docs/plans/Wave-1.5-CI15-A-CI-Readiness-Contract.md`. Official local verify command is `python -m pip install -r requirements-dev.txt` then `python tools/schema_check.py`. This is contract CI, not runtime CI. |

CI15-A closeout note, 2026-07-01:
- Meta published `docs/plans/Wave-1.5-CI15-A-CI-Readiness-Contract.md` as the accepted local contract-CI readiness contract.
- Official local verify sequence is `python -m pip install -r requirements-dev.txt` followed by `python tools/schema_check.py`.
- CI15-A defines scope only; it does not add GitHub Actions workflow files, runtime code, provider/model behavior, Unity work, scenarios, simulation logic, coverage hard gates, artifact upload, Refinery tooling, or formal-solver CI.
- Local verification evidence at closeout: `python -m pip install -r requirements-dev.txt` confirmed the dev dependency is satisfied, and `python tools/schema_check.py` passed against 16 schemas and 41 fixture entries.
- CI15-B is unblocked for Track E to implement the first reviewed contract CI workflow; CI15-C follows in the next sequential Track E step after the workflow artifact exists.

**✅ Step 2 — First CI implementation**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | CI15-B | CI15-A ✅ | Completed in `.github/workflows/contract-ci.yml`. The workflow runs the Wave 1 contract schema checker on push/PR, installs only `requirements-dev.txt`, uses read-only repository permissions, and does not use secrets, provider calls, Unity, C# runtime, OpenCode sessions, or private artifact upload. CI15-C waits for this workflow artifact. |

CI15-B closeout note, 2026-07-01:
- Track E added `.github/workflows/contract-ci.yml` as the first reviewed contract CI workflow.
- The workflow runs on `push` and `pull_request`, checks out the repo, sets up Python 3.12, runs `python -m pip install -r requirements-dev.txt`, then runs `python tools/schema_check.py`.
- The workflow sets `permissions: contents: read` and does not configure secrets, provider/model credentials, artifact upload, OpenCode sessions, Unity, C#/.NET runtime, scenarios, simulation logic, coverage hard gates, or Refinery/formal-solver CI.
- Local verification evidence at closeout: `python -m pip install -r requirements-dev.txt` confirmed the dev dependency is satisfied, and `python tools/schema_check.py` passed against 16 schemas and 41 fixture entries.
- CI15-C is the next sequential Track E step for the CI hygiene/leak guard against this workflow artifact.

**✅ Step 3 — CI hygiene/leak guard**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | CI15-C | CI15-B ✅ | Completed in `.github/workflows/contract-ci.yml`, `tools/ci_hygiene_check.py`, and `tools/ci_hygiene_check_tests.py`. The workflow now runs the hygiene guard before `tools/schema_check.py`; the guard enforces the frozen CI15-C invariants with durable stdlib proof coverage. |

CI15-C fix-loop note, 2026-07-02:
- Track E added `tools/ci_hygiene_check.py` as a stdlib-only guard for the contract CI workflow.
- `.github/workflows/contract-ci.yml` now runs `python tools/ci_hygiene_check.py` after installing dev requirements and before `python tools/schema_check.py`.
- RED step-review found false negatives in active run command/order checks, guard self-invocation enforcement, token/model scope bans, and negative proof coverage.
- Track E fix requires active `run:` line validation, command order enforcement, broader token/model bans, and deterministic negative proofs before re-review.
- CI15-D and CI15-E remain blocked until CI15-C receives Meta GREEN; Wave 2 remains blocked until the Wave 1.5 gate or an explicit Meta CI-debt exception.

CI15-C closeout note, 2026-07-03:
- Track E hardened `tools/ci_hygiene_check.py` to enforce active workflow run order, allowed step-level actions, exact top-level `permissions: contents: read`, no job-level reusable workflow `uses`, no active `secrets:` mappings, credential/runtime hard bans, and private/local path boundaries.
- Track E added `tools/ci_hygiene_check_tests.py` as durable stdlib-only proof coverage for the accepted RED findings and prior spoof classes, including wrong-scope `steps:`, nested `with.run`/`env.run`, scalar chomping variants, `apikey`, job-level `uses`, `secrets: inherit`, and permissions failures.
- Closeout verification passed: `python -m py_compile tools/ci_hygiene_check.py tools/ci_hygiene_check_tests.py`, `python tools/ci_hygiene_check_tests.py`, `python tools/ci_hygiene_check.py`, `python tools/schema_check.py`, diff hygiene, secrets scans, SAST on the CI guard files, and generated-cache absence checks.
- CI15-D and CI15-E are unblocked as the next sequential Wave 1.5 planning targets; Wave 2 remains blocked until the Wave 1.5 gate or an explicit Meta CI-debt exception.

CI review-scope freeze note:
- For CI15-C and later narrow CI guard slices, Meta should freeze a short acceptance contract before implementation review or re-review.
- The frozen contract should record the exact invariants that must pass plus the explicit out-of-scope CI/policy surfaces for that slice.
- Step review and Swarm review should block only on a direct bypass or violation of one frozen invariant unless Meta explicitly records a contract refreeze in this Combined plan.
- Broader GitHub Actions hardening concerns should route to later CI hardening debt by default rather than silently widening the current CI15-C acceptance bar.
- After two RED review-fix loops on one narrow CI slice, Meta should either refreeze the contract or stop the loop with an explicit owner-visible decision.

**✅ Step 4 — Future runtime and coverage slots**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | CI15-D | CI15-C ✅ | Completed as a docs-only slot map. Future runtime CI lanes are named but blocked until their runtime surfaces and local verify commands exist: `core-dotnet-ci`, `brain-python-ci`, `unity-client-ci`, and `scenario-replay-ci`. |
| Track E session | CI15-E | CI15-C ✅ | Completed as a docs-only coverage policy record. Coverage is report-only/later and must not become a hard threshold before stable runtime modules and a representative test corpus exist. |

CI15-D closeout note, 2026-07-03:
- Meta recorded future runtime CI lane slots only; no GitHub Actions workflow, runtime code, provider/model behavior, Unity project, scenario runner, replay runner, coverage gate, or simulation logic was added.
- `core-dotnet-ci` is blocked until Track B creates the deterministic C#/.NET core surface and an accepted local verify command.
- `brain-python-ci` is blocked until Track D/Track C create the Python brain/provider-runtime surface and an accepted non-secret local verify command.
- `unity-client-ci` is blocked until Track A creates the Unity client surface and an accepted local verify command.
- `scenario-replay-ci` is blocked until scenario/replay runner surfaces exist and artifact/replay evidence rules are accepted.
- Future activation of any runtime CI lane must preserve the existing contract-CI boundary: no private artifact upload, no implicit provider/model secrets, no OpenCode/FAL session execution, and no claim that green CI is domain approval.

CI15-E closeout note, 2026-07-03:
- Track E recorded coverage as report-only/later policy only; no workflow, tool, test, coverage report, badge, CI job, runtime code, provider/model behavior, Unity project, scenario runner, replay runner, simulation logic, Refinery tooling, or solver CI was added.
- Coverage absence must not fail Wave 1.5 CI.
- Coverage must not become a hard threshold before stable runtime modules and a representative test corpus exist.
- Future coverage activation is lane-by-lane after the relevant runtime lane has an accepted local verify command and stable test corpus evidence; it is not a global repository threshold.
- Green contract CI remains mechanical evidence only, not domain approval or runtime readiness.

**✅ Step 5 — Future formal-intervention CI slot**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | CI15-F | CI15-D ✅ + CI15-E ✅ | Completed as a docs-only slot map. The future `formal-intervention-ci` lane is named but blocked until a named Refinery family has fixtures, bridge/core differential checks, and no unsupported silent accepts. |

CI15-F closeout note, 2026-07-03:
- Meta recorded the future `formal-intervention-ci` lane only; no GitHub Actions workflow, Refinery runtime integration, solver invocation, Docker/Java dependency, bridge mapper, C#/.NET runtime code, Python brain runtime code, provider/model behavior, Unity project, scenario runner, replay runner, coverage gate, or simulation logic was added.
- The lane remains blocked until a named bounded intervention family exists with accepted fixtures, JSON Schema checks, Refinery model evidence, bridge/core differential checks, and explicit unsupported-surface handling.
- First intended hardening target remains a later Aster L1 `ToolActionRequest` / `WorkOrderRequest` intervention family, not Wave 1.5 contract CI.
- Future activation must preserve the no-overclaim boundary: `Refinery valid` is never domain approval or full-world correctness, and unsupported surfaces must not be silently accepted.
- Wave 1.5 contract CI remains limited to mechanical schema/hygiene evidence around `tools/schema_check.py` and does not run formal-intervention tooling.

**✅ Step 6 — Wave 1.5 closeout gate**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | Wave 1.5 gate | CI15-D ✅ + CI15-E ✅ + CI15-F ✅ | Completed. Wave 2 planning may proceed with contract CI in place; no explicit CI-debt exception is required. |

Wave 1.5 closeout note, 2026-07-03:
- Meta accepted Wave 1.5 without a CI-debt exception because CI15-A through CI15-F are complete and internally consistent.
- Accepted Wave 1.5 outputs now include the local contract-CI readiness contract, the reviewed contract CI workflow, the CI hygiene/leak guard with durable proof coverage, the future runtime CI lane slot map, the report-only/later coverage policy, and the future formal-intervention CI slot map.
- Wave 2 may begin with Track B `K2-A` / `K2-B`: create the first C# solution and headless CLI skeleton without brain/provider/Unity/runtime cross-dependencies.
- Green Wave 1.5 CI remains mechanical evidence only; it does not claim domain approval, runtime correctness, or formal-model execution readiness.

### Wave gate

Wave 1.5 passes when Ringfall has a narrow contract CI workflow protecting `tools/schema_check.py`, private/local state boundaries are preserved, future runtime/formal-intervention CI lanes are documented, and no runtime/provider/Unity/simulation/formal-solver scope has opened.

### Hold conditions
- CI requires secrets or provider/model credentials
- CI runs OpenCode sessions
- CI uploads private/local FAL, `.opencode`, `.swarm`, `data/runs`, or design-canon artifacts
- CI tries to build non-existent C#/.NET, Python brain, Unity, provider, scenario, or simulation surfaces
- CI tries to run Refinery/formal intervention checks before a named family, fixtures, bridge, and differential harness exist
- coverage is introduced as a broad hard gate before runtime modules exist
- green CI is represented as domain/FAL approval instead of mechanical evidence

### Post-closeout runtime-CI activation exception

Owner decision, 2026-08-08:

- The accepted CI15-D slot map remains complete and is not rewritten as prior implementation work.
- Current repository truth unblocks `core-dotnet-ci`: `src/ringfall-core/Ringfall.Core.sln` targets .NET 10, has an accepted local `dotnet test` surface, and the tracked K2-H fixture plus Core artifact smoke validator are present.
- Current repository truth unblocks `brain-python-ci`: `src/ringfall-brain/tests` supports stdlib unittest discovery, the deterministic dev/mock cognition artifact generator is present, and the B3-H Brain artifact smoke validator is present without a provider client or network/API call.
- `unity-client-ci` remains blocked because no accepted Unity client and local verify contract exist.
- `scenario-replay-ci` remains blocked because no accepted scenario/replay runner and replay-evidence contract exist.
- CI15-E remains authoritative: coverage may be reported later, but this activation adds no hard coverage threshold.
- CI15-F remains separate and inactive: `CI15-G` adds no Refinery, solver, bridge, or formal-intervention CI.

Activation Epic:

- ✅ **CI15-G** Core/Brain runtime CI activation — **Owner: Track E**; **Accountable Lane / class / profile: Track E / TRACK / track-e**; accepted and closed under candidate `.github/workflows/runtime-ci.yml#d3ea9da19eac8504d788b3478c6bfbf08714ee1162e86d0860baa5a69227b994`, `GREEN`, exact `ACK_ONLY`, and implementation commit `1f6d036d2d0dd2f214f2190aec166340b14c967b`; local mechanical evidence passed; no push or remote Actions run occurred.

**✅ Post-closeout Step 7 — Core/Brain runtime CI activation**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | CI15-G | CI15-C/D/E ✅ + Wave 2 gate ✅ + Wave 3 gate ✅ + Owner activation decision 2026-08-08 | Completed, accepted, and closed under candidate `.github/workflows/runtime-ci.yml#d3ea9da19eac8504d788b3478c6bfbf08714ee1162e86d0860baa5a69227b994`, `GREEN`, exact Track E `ACK_ONLY`, and implementation commit `1f6d036d2d0dd2f214f2190aec166340b14c967b`. The separate workflow activates only `core-dotnet-ci` and `brain-python-ci`; no push or remote Actions run occurred. |

CI15-G frozen acceptance/evidence contract:

- Runtime CI must run `dotnet test src/ringfall-core/Ringfall.Core.sln`.
- Runtime CI must run Brain unittest discovery with `PYTHONPATH=src/ringfall-brain python -m unittest discover -s src/ringfall-brain/tests -p "test*.py"` or the runner-OS-equivalent environment binding with identical discovery scope.
- Runtime CI must run `python tools/core_artifact_smoke_tests.py`.
- Runtime CI must run `python tools/core_artifact_smoke.py tools/fixtures/k2h-core-artifact-bundle` against the tracked fixture.
- Runtime CI must run `python tools/brain_artifact_smoke_tests.py`.
- Runtime CI must generate the deterministic dev/mock packet, cognition trace, and cost event bundle through `python -m ringfall_brain.cli mock cognition` into a fresh CI temporary directory, then run `python tools/brain_artifact_smoke.py` against that generated directory.
- The workflow must use top-level `permissions: contents: read`; it must not reference repository/provider secrets, make provider or network/API calls, upload artifacts, enforce a coverage threshold, or invoke Unity, scenario/replay, simulation, Refinery/solver, OpenCode, or FAL runtime.
- Generated Brain artifacts are ephemeral mechanical evidence in the CI temporary directory only. They are not uploaded, committed, treated as canonical provider evidence, or represented as domain approval.
- Track E owns `/seq-next`, plan review follow-up, implementation, verification, review-fix, and closeout for CI15-G. Meta owns sequencing and Meta review gates only.
- Local reconciliation evidence on 2026-08-08 passed: Core solution tests `333/333`, Brain discovery `49/49`, Core artifact smoke tests `32/32`, tracked K2-H bundle smoke, Brain artifact smoke tests `31/31`, and generated temporary dev/mock Brain bundle smoke.
- This Owner-directed Combined update is external to the frozen A4-F/A4-J cycle-3 payload. It authorizes no A4 candidate mutation or CI work absorption. Because the prior A4 evidence hash-pinned the former Combined bytes as a read-only exclusion, that prior exclusion proof must not be silently reused after this governance update; A4 remains a separate frozen lifecycle requiring its own explicit continuity handling.

---

## Wave 2 — Deterministic core and first headless state

**Wave goal:** Build the first C#/.NET headless deterministic simulation core that can load a scenario, tick, write event logs, and emit state diffs without LLMs.

**Primary value:** Prove the sim exists independently of models and UI.

**Primary owner(s):** Track B

**Secondary support:** Track E for artifact smoke; Track A may start artifact-reader prep after manifest shape

### Mandatory outputs
- ✅ C# solution with `Ringfall.Core`, `Ringfall.Headless`, tests
- ✅ initial FP1 state subset loads
- ✅ T0 tick executes deterministically
- ✅ Aster Heat Alarm seed produces event/state diff
- ✅ run manifest, initial/final snapshots, event log, state diffs written

### Sprint breakdown

#### Sprint W2-S1 — C# solution and headless runner

**Owner priority:** Track B

Epics:
- ✅ **K2-A** Create solution/projects — **Owner: Track B**
- ✅ **K2-B** Headless CLI skeleton — **Owner: Track B**

#### Sprint W2-S2 — FP1 state subset

**Owner priority:** Track B

Epics:
- ✅ **K2-C** Aster R2/R5/R6/R10 state subset — **Owner: Track B**
- ✅ **K2-D** Actor/crew basic state — **Owner: Track B**
- ✅ **K2-E** Vireo/Morrow/Black Seam stubs — **Owner: Track B**

#### Sprint W2-S3 — Deterministic tick and artifacts

**Owner priority:** Track B + Track E

Epics:
- ✅ **K2-F** T0 tick deterministic update — **Owner: Track B**
- ✅ **K2-G** Event log/state diff writers — **Owner: Track B**
- ✅ **K2-H** Core artifact smoke validation — **Owner: Track E**

### Execution Steps

**✅ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | K2-A, K2-B | Wave 1 ✅ + Wave 1.5 ✅ or explicit Meta CI-debt exception | Completed. Buildable C# core/headless shell exists under `src/ringfall-core`; no brain/provider/Unity refs. |

W2-S1 closeout note, 2026-07-05:
- Track B added the first buildable C# solution under `src/ringfall-core` with `Ringfall.Core`, `Ringfall.Headless`, and `Ringfall.Core.Tests`.
- The CLI is shell-only: `--help`, `--version`, and deterministic unknown-argument failure are accepted. No scenario execution, state model, T0 tick, artifact writers, provider/brain code, Unity/client code, schema changes, CI changes, or Refinery/formal-gate runtime was added.
- Verification passed for build, test, CLI smoke, project-reference checks, contract schema checker, CI hygiene guard, diff whitespace, forbidden-scope search, and source secrets scan.
- Carry-forward gate for Step 2/K2-C-K2-E: before CLI behavior grows beyond shell-only, check whether process-level CLI tests are in-scope now, not yet in scope, or already resolved.
- Carry-forward gate for future command-surface expansion: revisit `CoreInfo.SupportedCommands` immutability before in-process consumers or a mutable command registry appear.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside this step and must not be treated as K2-A/K2-B product scope.

**✅ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | K2-C, K2-D, K2-E | K2-A ✅ + K2-B ✅ | Completed. Added minimal state model and scenario loader. CLI behavior remained shell-only; `CoreInfo.SupportedCommands` is exposed through a read-only command list. |

W2-S2 closeout note, 2026-07-06:
- Track B added the first internal `WorldState` subset under `src/ringfall-core` with Aster `R2`/`R5`/`R6`/`R10`, required actors `A1`/`A2`/`A4`/`A6`/`A9`, required crew `crew_aster_repair_02`, and Vireo/Morrow/Black Seam stub sectors.
- `InitialStateLoader` owns deterministic fixture-load validation and rejects duplicate system IDs, missing required actors/crew/stub sectors, unknown crew actor refs, malformed structural inputs, invalid/default seeds, undefined or numeric metric visibility values, and non-finite metric values.
- `WorldStateJsonSerializer` remains a lower-level utility with private serializer options and no scenario-validation exception coupling.
- Verification passed for targeted loader/serializer tests, full build/test, CLI smoke, schema checker, CI hygiene guard, diff whitespace, forbidden-scope search, and source secrets scan.
- No provider/brain code, Unity/client code, schema changes, CI changes, T0 tick, artifact writers, event logs, state diffs, scenario-output folders, or Refinery/formal-gate runtime was added.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside this step and must not be treated as K2-C/K2-D/K2-E product scope.

**✅ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | K2-F | K2-C/D/E ✅ | Completed. Implemented deterministic T0 Aster R2 heat-alarm tick. |

**✅ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | K2-G | K2-F ✅ | Completed. Implemented event log/state diff artifacts and run artifact writer. |

W2-S3 Track B closeout note, 2026-07-07:
- Track B added deterministic T0 Aster R2 heat-alarm behavior under `src/ringfall-core` with threshold trigger semantics: `gridLoad >= 0.65` and `thermalDebt >= 0.40`.
- The T0 tick emits one internal Aster heat-alarm event, preserves shell-only CLI behavior, and writes the approved core artifact tree: `manifest.json`, initial/final snapshots, `events/event-log.json`, and `state-diffs/state-diff-t000.json`.
- `StateDiff` artifacts use `source_action_trace_id = "system-t0-tick"` for the system tick placeholder. The event log remains an internal Track B artifact shape, not a public schema.
- Manifest artifact refs remain schema-checker-safe and include only `run_manifest` and `state_diff`; snapshot and event-log files are present in the bundle but not advertised as manifest `artifact_refs`.
- Verification passed for targeted T0/writer tests, full build/test, CLI smoke, schema checker, CI hygiene guard, diff whitespace, forbidden-scope search, and source secrets scan. Step-review synthesis accepted after adding threshold boundary, byte-level stability, writer guard/reuse, and persisted state-diff old/new assertions.
- No provider/brain code, Unity/client code, schema changes, CI changes, Track E validator work, generated `data/runs` artifacts, or Refinery/formal-gate runtime was added.
- Carry-forward gate for K2-H: Track E owns generated artifact bundle/schema smoke validation, including generated `manifest.json` and `state-diff-t000.json` interaction with existing schemas.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside this step and must not be treated as K2-F/K2-G product scope.

**✅ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | K2-H | K2-G ✅ | Completed. Validated the generated core artifact bundle against accepted public schemas and internal bundle smoke rules. |

W2-S3 Track E closeout note, 2026-07-07:
- Track E added `tools/core_artifact_smoke.py` and `tools/core_artifact_smoke_tests.py` as the K2-H artifact smoke validator and focused regression suite for the current core artifact bundle.
- The smoke validates `manifest.json` against `run-manifest.schema.json` and `state-diffs/state-diff-t000.json` against `state-diff.schema.json`, enforces exact `ref_type` + `artifact_uri` pairings for `run_manifest -> manifest.json` and `state_diff -> state-diffs/state-diff-t000.json`, and keeps `ref_id` exactness out of K2-H scope by Meta decision.
- Snapshot files and the internal event log remain existence/basic JSON/internal-smoke only; no public snapshot or event-log schema was introduced.
- Timestamp validation now rejects non-RFC3339 forms including space separators, missing timezones, impossible date/time fields, and invalid timezone offsets; focused validator tests cover those cases plus URI safety, all-event hidden leak scanning, CLI success/failure behavior, and internal JSON failure modes.
- Track E added a semantic JSON fixture drift guard in `RunArtifactWriterTests` that compares the checked-in K2-H fixture bundle against current `RunArtifactWriter` output while ignoring object property order and preserving array order.
- Final Meta + Swarm step-review synthesis was GREEN. Verification passed for K2-H smoke, 32 validator tests, contract schema check, CI hygiene check, targeted `RunArtifactWriterTests`, forbidden-scope search, diff hygiene, and Swarm secrets scan.
- No schema body changes, CI workflow changes, Track B runtime writer changes, provider/brain/OpenRouter work, Unity/client work, Refinery/formal runtime, coverage gate, generated `data/runs` artifact, or README/frontier work beyond this closeout was added.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside K2-H scope and must not be treated as product work.

**✅ Step 6**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | Wave 2 closeout | K2-H ✅ | Completed. Wave 2 gate passed: core remains independent, and Wave 3 may begin against stable Wave 2 core artifacts without mutating sim truth. |

Wave 2 closeout note, 2026-07-07:
- Meta gate result: **PASS**. The no-LLM Aster seed run is deterministic and writes the accepted core artifact tree: `manifest.json`, initial/final snapshots, `events/event-log.json`, and `state-diffs/state-diff-t000.json`.
- Closeout verification passed: `python tools/core_artifact_smoke.py tools/fixtures/k2h-core-artifact-bundle`, `python tools/core_artifact_smoke_tests.py`, `python tools/schema_check.py`, `python tools/ci_hygiene_check.py`, `dotnet test src/ringfall-core/Ringfall.Core.sln`, and source secrets scan.
- Source-boundary search over `src/ringfall-core` `.cs`, `.csproj`, and `.sln` files found no brain/OpenRouter/provider/Unity/Refinery/solver/formal references. Generated `.NET` build-output hits are not source dependencies.
- Wave 3 may start with `B3-A`/`B3-B`: create the Python brain project/CLI and model-policy loader without real API calls, Core mutation, Unity/client work, schema-body changes, runtime Refinery/solver tooling, or coverage hard gates.
- Carry-forward routes remain active for Wave 3: brain outputs must stay strict packet/candidate-fact shaped, CostEvent provider/model evidence is deferred until runtime provider artifacts exist, and positive memory examples are only in scope if a later accepted step opens them or records them as not yet in scope.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside Wave 2 closeout scope and must not be treated as product work.

### Optional parallel side-lanes

These can run after Wave 1 contract gate, while Track B builds the deterministic core.

- **OSL-W2-A — Track D brain skeleton scaffold**
  - prereq: Wave 1 contract gate
  - output: Python project skeleton notes or non-invasive scaffold plan
  - must not depend on core runtime
  - should not make real OpenRouter calls

- **OSL-W2-B — Track E artifact bundle validator draft**
  - prereq: artifact schemas exist
  - output: validator/test plan against sample bundles
  - may use fixtures only
  - must carry the Track A C1-K route forward if it touches bundle examples: before serious loader work, a connected sample bundle should demonstrate manifest -> cognition/action -> state/eval relationships

- **OSL-W2-C — Track A Unity artifact-loader skeleton planning**
  - prereq: manifest/event schema stable enough
  - output: view-model and loader assumptions
  - no Unity sim truth, no gameplay
  - must carry the Track A C1-K route forward: connected artifact bundle graph assumptions need Track B/E review if they affect contracts or validation

- **OSL-W2-D — Track B/E Refinery formal-gate spike planning**
  - prereq: Wave 1.5 future formal-intervention CI slot recorded; no runtime dependency required
  - output: design-only candidate for the F0 artifact-bundle graph family and F1 Aster L1 action/work-order family
  - must not add Refinery runtime dependency, Docker/Java wiring, solver CI, C# bridge, Python bridge, or schema-body changes
  - must classify every proposed check as `proved_by_refinery`, `guarded_by_core_validator`, `schema_only`, `observability_only`, or `unsupported`

These side-lanes are useful because they touch separate paths. They must return merge briefs before being absorbed into Wave 3/10 work.

### Wave gate

Wave 2 passes when a no-LLM Aster seed run is deterministic and writes valid manifest/snapshot/event/state-diff artifacts.

Gate result, 2026-07-07: **PASS** through the Step 6 Meta closeout gate.

### Hold conditions
- core references brain/OpenRouter/Unity
- state cannot serialize
- determinism not controlled
- no artifact output
- artifact bundle validation ignores the routed C1-K loader-graph concern without marking it in-scope, not-yet-in-scope, or already resolved
- Refinery/formal-gate planning claims full-world validation or creates a hard Wave 2 dependency

---

## Wave 3 — Brain service, model policy, mock/OpenRouter cognition path

**Wave goal:** Create Python brain service/CLI with model policy, mock provider, strict JSON parsing, cognition traces, and optional OpenRouter path.

**Primary value:** Prove cognition can happen without touching sim truth directly.

**Primary owner(s):** Track D + Track C

**Secondary support:** Track B schema compatibility; Track E trace/cost checks

### Mandatory outputs
- ⬜ Python brain project skeleton
- ⬜ model policy loader
- ⬜ mock provider
- ⬜ OpenRouter provider shell
- ⬜ strict JSON parser/validator
- ⬜ designated output-area discipline for future formal intervention gates: model output is packet/candidate-fact shaped, not direct patches
- ⬜ cognition trace writer
- ⬜ cost tracker
- ⬜ L1 pulse prompt/context template

### Sprint breakdown

#### Sprint W3-S1 — Brain skeleton and model policy

**Owner priority:** Track D

Epics:
- ✅ **B3-A** Python project + CLI — **Owner: Track D**
- ✅ **B3-B** Model policy loader and run mode handling — **Owner: Track D**

#### Sprint W3-S2 — Provider and strict output

**Owner priority:** Track D

Epics:
- ✅ **B3-C** Mock provider returns valid packet — **Owner: Track D**
- ✅ **B3-D** Strict JSON schema parser/validator — **Owner: Track D**
- ✅ **B3-E** OpenRouter provider shell/env handling — **Owner: Track D**

#### Sprint W3-S3 — First L1 cognition semantics

**Owner priority:** Track C + Track D/E

Epics:
- ✅ **B3-F** L1 pulse context/prompt template — **Owner: Track C**
- ✅ **B3-G** Cognition trace + cost event — **Owner: Track D**
- ✅ **B3-H** Brain artifact smoke — **Owner: Track E**

### Execution Steps

**✅ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | B3-A, B3-B | Wave 1 ✅ | Completed. Created stdlib-only Python brain CLI skeleton and local JSON model-policy loader; no real API/provider/runtime behavior. |

W3-S1 closeout note, 2026-07-09:
- Track D added the first `src/ringfall-brain` Python brain package skeleton with local CLI entrypoint, package README, JSON model-policy fixture, model-policy loader, and focused unittest coverage.
- The CLI supports `--help`, `--version`, and `policy check --policy <path> --mode <disabled|mock|manual>` only. Incomplete `policy` command paths fail closed with non-zero status.
- The model-policy loader is stdlib-only and enforces Step-1-local run modes through `SUPPORTED_STEP_ONE_RUN_MODES`; policy-declared unsupported modes such as `canonical` are rejected at the loader boundary, not only by CLI argparse.
- `src/ringfall-brain/README.md` documents the accepted Step-1 invocation contract: package-root execution or explicit `PYTHONPATH`; no installed console script, install contract, CI lane, provider/API call path, credential handling, prompt runtime, trace writer, or cost writer was introduced.
- Final Meta + Swarm review synthesis was GREEN after review-fix. Verification evidence included 15 unittests, CLI smoke for help/version and valid modes, schema check, CI hygiene check, boundary searches, secrets scan, and diff/status hygiene.
- No Core/C# changes, Unity/client work, schema-body changes, root YAML config changes, workflow/CI changes, provider/API/network/env behavior, prompt semantics, trace/cost writer, Refinery/solver runtime, or generated run artifacts were added.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside B3-A/B3-B scope and must not be treated as product work.

**✅ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | B3-C, B3-D | B3-A/B ✅ | Completed. Added deterministic mock AvatarPulsePacket output, reject-only schema validation, and local `mock pulse` CLI smoke. |
| Track C session | B3-F draft | packet schema exists | Completed. Added non-runtime L1 pulse context/prompt boundaries with no hidden truth in actor-authored sample output. |

W3-S2 closeout note, 2026-07-09:
- Track D added deterministic mock `AvatarPulsePacket` output under `src/ringfall-brain`, a local reject-only JSON Schema validator, focused tests, and the `mock pulse --schema <path>` CLI smoke path.
- The mock output uses the minimal accepted `AvatarPulsePacket` required fields and validates against the existing `avatar-pulse-packet.schema.json`; schema ownership remains with `src/ringfall-contracts` and no schema body or contract example changed.
- Track D codified the existing repo `jsonschema>=4.18,<5` dependency in `src/ringfall-brain/pyproject.toml` because B3-D imports it directly; no CI lane, console script, provider/API call path, credential handling, trace writer, cost writer, generated artifact, or Core integration was added.
- Track C added markdown-only prompt/context documentation under `src/ringfall-brain/ringfall_brain/prompts`, defining L1 `AvatarPulsePacket` context boundaries, A1/Aster example stance, output discipline, Track D handoff notes, and explicit deferrals.
- The B3-F sample output uses visible/belief-bound rationale language; hidden-world vocabulary remains only in forbidden-context teaching and not in actor-authored sample output.
- Final Meta + Swarm review synthesis was GREEN after Track C review-fix. Verification evidence included 26 brain unittests, CLI smoke, schema check, CI hygiene check, boundary searches, prompt-doc hidden-term review, and diff/status hygiene.
- No real provider/API/OpenRouter calls, provider credentials, `.env` handling, Core/C# changes, Unity/client work, schema-body changes, root YAML config changes, workflow/CI changes, prompt runtime loader, trace/cost writer, Refinery/solver runtime, or generated `data/runs` artifact was added.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside Wave 3 Step 2 scope and must not be treated as product work.

**✅ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | B3-E, B3-G | B3-D ✅ and B3-F draft accepted | Completed. Added shell-only OpenRouter env checks and deterministic dev/mock cognition trace + cost artifacts. |

W3-S3 closeout note, 2026-07-09:
- Track D added shell-only OpenRouter environment validation under `src/ringfall-brain`, exposed through `provider openrouter check-env`; the check reads process environment only, performs no network/API call, reads no `.env` file, creates no provider client, and emits only allowlisted public metadata.
- The OpenRouter shell output reports `api_key_present`, model metadata, and sanitized base URL metadata only. Raw `OPENROUTER_API_KEY` and raw `OPENROUTER_BASE_URL` values are not printed or stored in public config output; adversarial URL tests cover userinfo, path, query, token, fragment, malformed URL, and whitespace cases.
- Track D added deterministic dev/mock cognition artifacts using the existing mock `AvatarPulsePacket`: `avatar-pulse-packet.json`, `cognition-trace.json`, and `cost-event.json` are written only when `mock cognition --output-dir <path>` is explicitly supplied. Without `--output-dir`, the CLI validates and prints a bounded summary only.
- The cognition trace and cost event validate against the existing `CognitionTrace` and `CostEvent` schemas without schema body/example changes. The artifacts are labeled dev/mock evidence and are not canonical provider evidence.
- Final Meta + Swarm review synthesis was GREEN after review-fix for the base URL credential echo blocker. Verification evidence included 40 brain unittests, targeted provider/CLI adversarial redaction tests, CLI smoke, py_compile, schema check, CI hygiene check, diff check, secrets scan, and forbidden-path boundary review.
- No real provider/API/OpenRouter call path, provider credential output, `.env` handling, Core/C# changes, Unity/client work, schema-body changes, root YAML config changes, workflow/CI changes, prompt runtime loader, model-policy OpenRouter lane, Refinery/solver runtime, or generated default run artifact was added.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside Wave 3 Step 3 scope and must not be treated as product work.

**✅ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | B3-H | B3-G ✅ | Completed. Added deterministic brain artifact smoke validation for the accepted dev/mock packet, cognition trace, and cost event bundle. |

W3-S4 closeout note, 2026-07-11:
- Track E added `tools/brain_artifact_smoke.py` and a focused standalone regression suite in `tools/brain_artifact_smoke_tests.py` for the three-file B3-G dev/mock artifact directory.
- The validator enforces the exact top-level file set, strict JSON parsing, duplicate-key rejection, public schema validation, packet/trace/cost cross-links, context and prompt provenance types, dev/mock provider and zero-cost boundaries, retry/fallback consistency, and bounded CLI failures.
- RingFall safety smoke rejects direct world-mutation keys, hidden truth strings, non-standard or non-finite numbers, and malformed artifact evidence while allowing legitimate finite L1 status and belief-confidence values such as numeric `0.41` and `0.46`.
- The B3-H-local packet boundary requires `issuer_layer = L1` and `issuer_id = actor_id`; these are smoke rules for the accepted mock L1 artifact and do not modify the global packet schema.
- Final frozen Meta review was GREEN. Verification evidence included 31 focused B3-H categories, generated B3-G artifact smoke, the existing 40 brain tests, schema and CI hygiene checks, py_compile, secrets scans, whitespace checks, and scope/status review.
- No Track D runtime, schema body/example, Core/C#, Unity/client, Refinery/formal runtime, workflow/CI, root config, generated `data/runs` artifact, or provider credential behavior was changed.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside Wave 3 Step 4 scope and must not be treated as product work.

**✅ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | Wave 3 closeout | B3-H ✅ | Completed. Confirmed the accepted cognition path emits strict packet/trace/cost evidence only and cannot mutate Core state. |

Wave 3 closeout note, 2026-07-11:
- Wave 3 is accepted through B3-A/B/C/D/E/F/G/H and the Meta closeout gate. The brain package provides a local CLI/policy shell, deterministic mock `AvatarPulsePacket`, strict schema validation, non-runtime L1 prompt/context guidance, shell-only OpenRouter environment checks, deterministic dev/mock cognition trace + cost event output, and Track E artifact smoke validation.
- The accepted path emits packet, cognition-trace, and cost-event evidence only. It has no Core/C# reference or state-apply path, and B3-H rejects direct world-mutation keys, unbounded commands, malformed evidence, hidden-truth strings, broken provenance, non-L1 mock packets, and inconsistent dev/mock cost metadata.
- OpenRouter remains configuration/env validation only: no provider client, network/API call, credential output, `.env` loading, model-policy provider lane, or canonical provider evidence was added.
- Contract schemas and examples remain owned by `src/ringfall-contracts`; Wave 3 added no schema-body change, runtime schema service, generated bindings, or contract ownership transfer.
- Prompt runtime/rendering, real model execution, Core mutation, Unity/client work, Refinery/formal runtime, CI activation, coverage hard gates, committed generated artifacts, and Wave 4 action/tool/crew implementation remain deferred.
- Final evidence included 31 focused B3-H categories, 40 brain unittests, packet/trace/cost schema validation, schema and CI hygiene checks, py_compile, secrets scans, whitespace/diff checks, and explicit scope/status review.
- The C1-K CostEvent provider-evidence reconciliation route remains active for the first real provider call; positive memory examples remain deferred to an accepted memory-scope step; formal-gate output-area discipline remains a Wave 4/later responsibility.
- The unrelated `.gitignore` `ops/temp/` quarantine change remains outside Wave 3 scope and must not be treated as product work.

### Optional parallel side-lanes

- **OSL-W3-A — Track B core context export prep**
  - prereq: Wave 2 core state subset exists
  - output: note/draft for how core will expose observable context packets
  - useful for Wave 4
  - must not change schemas without Wave 1 contract protocol

- **OSL-W3-B — Track C A1 role-card draft**
  - prereq: actor census and packet schema exists
  - output: A1 senior grid runner draft role card
  - can feed Wave 4 Step 1

- **OSL-W3-C — Track E cognition trace eval smoke draft**
  - prereq: cognition trace schema exists
  - output: deterministic checks for schema/cost trace presence

Wave 3 carry-forward routes:
- Track D owns the C1-K CostEvent provider/model evidence route. At the first provider/runtime implementation or runtime artifact bundle validation gate, CostEvent must be reconcilable with real provider request/response evidence before canonical provider evidence.
- Track C owns the C1-K positive memory example route if Wave 3 expands prompt-memory fixtures. Positive examples for rumor, belief, official_line, and withheld_item must be added or explicitly judged not yet in scope, with Track B/E review if schemas, examples, or tooling are touched.
- Track D/C own the future formal-gate output-area discipline: brain responses must remain strict packet/candidate-fact outputs that can be rejected, repaired, or classified unsupported before any Core apply.

Do not start full L1 scene semantics before B3-F draft and strict JSON path are reviewed.

### Wave gate

Wave 3 passes when mock cognition creates a schema-valid L1 pulse and a cognition/cost trace; OpenRouter path exists but may remain manual.

### Hold conditions
- brain mutates world state
- hidden truth appears in L1 context
- no cost trace
- strict JSON not enforced
- model output bypasses the future formal-gate-compatible candidate output area by emitting direct world patches or unbounded commands
- real API key committed
- real/manual provider evidence cannot be reconciled to CostEvent records once provider calls are enabled

---

## Wave 4 — L1 action/tool/crew vertical: Aster Heat Alarm

**Wave goal:** Build the first real Ringfall vertical: A1 sees an Aster heat alarm, emits cognition, uses tool/crew packets, core validates/executes, and artifacts prove it.

**Primary value:** Prove LLM minds + deterministic hands in a live FP1 scenario.

**Primary owner(s):** Track B + Track C + Track D + Track E

**Secondary support:** Track A may consume artifacts in parallel

### Mandatory outputs
- ✅ Aster actor/context data
- ⬜ A1/A2/A4/A6/A9 minimal actors
- ✅ crew_aster_repair_02
- ✅ local_grid_panel + maintenance_console minimal
- ⬜ WorkOrderRequest/ToolAction execution
- ⬜ Aster F1 formal intervention gate for L1 ToolAction/WorkOrder candidate facts, report-only during integration and hard before Wave 4 closeout
- ⬜ ExecutionResult/VisibilityPartition
- ⬜ Aster cognition/action/state/memory/cost traces

### Sprint breakdown

#### Sprint W4-S1 — Aster actor and tool context

**Owner priority:** Track B + Track C

Epics:
- ✅ **A4-A** Aster actor records and local observations — **Owner: Track C/B**; accepted and operationally closed under manifest `F7573FBDBC17F3B54314C1489C9DE5AEA5C869684139AA7F89C1F8E756701A14` and commit `e08ede472e192169968ac60aa572e49797e0628a`
- ✅ **A4-B** crew_aster_repair_02 and crew state — **Owner: Track B**; accepted and operationally closed under manifest `1FA8D0819505633D25405DB8DBFE4C194E8EA48A210F9C6EB861F7AA5C20696C` and commit `8bc8707a52cabc7403f2376a47635faa269660d4`
- ✅ **A4-C** local_grid_panel / maintenance_console minimal contracts — **Owner: Track B**; accepted and operationally closed in the same bundled assignment under manifest `1FA8D0819505633D25405DB8DBFE4C194E8EA48A210F9C6EB861F7AA5C20696C` and commit `8bc8707a52cabc7403f2376a47635faa269660d4`

#### Sprint W4-S2 — L1 scene cognition and action validation

**Owner priority:** Track C + Track D + Track B

Epics:
- ✅ **A4-D** A1 pulse/scene prompt and context — **Owner: Track C**; accepted and operationally closed under manifest `0DB1C3811D12B83F863BB78CE3F856612C7904564250B6AB3DB270DADB80CB2E` and commit `f192a2d0fbdc56289ab8b812df714bfc72ab0883`
- ✅ **A4-E** Brain emits ToolAction/WorkOrder packets — **Owner: Track D**; accepted and operationally closed after finding-bound FIX_RECHECK `GREEN`, verification `PASS`, exact `ACK_ONLY`, and commit `9a90c4ed6ccebb88c82c02ffb2e66875f59245e9`
- ✅ **A4-F** Core validates authority/tool/crew packets — **Owner: Track B**; accepted and operationally closed with the report-only A4-J draft under manifest `2A95C26DC8D7D1B9D671D5245DB78998423AE5AC5DE4AC320670E5BD916AE9` and commit `6db0be11ff526196b81963fee72f01380e923b59`
- 🔄 **A4-J** Aster F1 formal intervention gate — **Owner: Track B/E**; Track B report-only draft accepted with A4-F at `6db0be11ff526196b81963fee72f01380e923b59`; Track E's scoped differential evidence is locally closed at `dc4f8fd57514dd6e48c1d871857812532ffe465f`, pending integration and the separate Wave 4 gate

#### Sprint W4-S3 — End-to-end Aster Heat Alarm

**Owner priority:** Track B/D/E

Epics:
- ✅ **A4-G** Execute tool/crew effects and state diff — **Owner: Track B**; accepted at `74249913b7bc7766da691963099e884c632070d2`, integrated by PR #4 at `cc067ece4f3b699abbec8f7293daabd75a4ec545`
- ✅ **A4-H** Write cognition/action/cost artifacts — **Owner: Track D/B**; accepted at `773d7de22c91039889d8b1ed40355ed39d65f085`, integrated by PR #1 at `b47d0d4c15b0c363bd969d5c7953cabb7488b32f`
- ✅ **A4-I** Aster vertical eval smoke — **Owner: Track E**; locally closed scoped evidence at `dc4f8fd57514dd6e48c1d871857812532ffe465f`, pending integration

### Execution Steps

**✅ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C session | A4-A | Wave 2/3 ✅ | Full lifecycle assignment accepted and operationally closed under manifest `F7573FBDBC17F3B54314C1489C9DE5AEA5C869684139AA7F89C1F8E756701A14` and commit `e08ede472e192169968ac60aa572e49797e0628a`. The mandatory complete deep review is `GREEN`, its closeout disposition is `ALLOWED`, and Track C returned exact `ACK_ONLY`. The internal pre-release `WorldState 0.1` fixtures and snapshots migrated atomically; no backward-loader compatibility shim is required. |
| Track B session | A4-B, A4-C | A4-A ✅ + Meta sequencing update ✅ | Full lifecycle assignment accepted and operationally closed under manifest `1FA8D0819505633D25405DB8DBFE4C194E8EA48A210F9C6EB861F7AA5C20696C` and commit `8bc8707a52cabc7403f2376a47635faa269660d4`. The accepted-state preflight passed against A4-A commit `e08ede472e192169968ac60aa572e49797e0628a`; implementation preserved A4-B crew state -> A4-C tool surfaces -> shared verification. The mandatory complete deep review is `GREEN`, its closeout disposition is `ALLOWED`, and Track B returned exact `ACK_ONLY`. |

Step 1 lifecycle note:
- both rows were independently startable for planning/review from the accepted Wave 2/3 frontier;
- Track B planning/review completed before A4-A acceptance, and the Meta sequencing update was satisfied before implementation;
- the accepted-state preflight found no material A4-A drift, and the bundled A4-B/A4-C implementation, shared verification, deep review, exact `ACK_ONLY`, and lifecycle commit are complete;
- Step 1 is `✅`; its two assignments are accepted and operationally closed, so the independent Step 2 rows may start.

**✅ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C session | A4-D | A4-A ✅ | Full lifecycle assignment accepted and operationally closed under manifest `0DB1C3811D12B83F863BB78CE3F856612C7904564250B6AB3DB270DADB80CB2E` and commit `f192a2d0fbdc56289ab8b812df714bfc72ab0883`. The final standard review is `GREEN`, its closeout disposition is `ALLOWED`, and Track C returned exact `ACK_ONLY`. |
| Track B session | A4-F, A4-J draft | A4-B/C ✅ | Full lifecycle assignment accepted and operationally closed under post-CI manifest `2A95C26DC8D7D1B9D671D5245DB78998423AE5AC5DE4AC320670E5BD916AE9` and commit `6db0be11ff526196b81963fee72f01380e923b59`. The standard review is `GREEN`, its closeout disposition is `ALLOWED`, and Track B returned exact `ACK_ONLY`. A4-F authority validation is complete; A4-J then awaited Track E differential evidence, now locally closed for the reviewed scope in Step 7. |

Step 2 lifecycle note:
- A4-D and A4-F/A4-J draft remained independent throughout planning, implementation, review, fix, and closeout;
- both candidates preserved their cross-lane exclusions and were committed through separate exact-path closeouts with no push;
- Step 2 is `✅`; it opened A4-E as the then-next sequential assignment. A4-J Track E evidence was subsequently sequenced through Steps 5–7 and is now locally closed for the reviewed scope in Step 7.

**✅ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | A4-E | A4-D ✅ and Wave 3 ✅ | Full lifecycle assignment accepted and operationally closed at commit `9a90c4ed6ccebb88c82c02ffb2e66875f59245e9`. The finding-bound Meta FIX_RECHECK is `GREEN`, all four accepted findings are resolved, verification is `PASS`, and Track D returned exact `ACK_ONLY`. No push was performed. |

Step 3 lifecycle note:
- A4-E preserved strict candidate-only ToolAction/WorkOrder emission and left Core authority/execution to A4-F/A4-G;
- the recovered implementation was not resent, and the review-fix cycle closed findings `A4E-RFR-001`, `A4E-RFR-002`, `A4E-TE-001`, and `A4E-TE-002`;
- Step 3 is `✅`, so both independent Step 4 planning rows are target-ready.

**✅ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | A4-G | A4-E/F ✅ | Accepted after final FIX_RECHECK GREEN/ALLOWED and exact Track B ACK_ONLY; closed at `74249913b7bc7766da691963099e884c632070d2`, integrated by PR #4 at `cc067ece4f3b699abbec8f7293daabd75a4ec545`. Core retains execution/state-diff authority. |
| Track D session | A4-H cognition side | A4-E ✅ | Accepted after final FIX_RECHECK GREEN/PASS/ALLOWED and exact Track D ACK_ONLY; closed at `773d7de22c91039889d8b1ed40355ed39d65f085`, integrated by PR #1 at `b47d0d4c15b0c363bd969d5c7953cabb7488b32f`. Candidate-only cognition/action/cost artifacts retain the accepted A4-E interface. |

Step 4 lifecycle note:
- Both independent rows are accepted and integrated in `main` at `cc067ece4f3b699abbec8f7293daabd75a4ec545`, tree `11baf448b6406ff1c8aa9e0013128b3093d5866d`; Runtime CI `35902437149` and Contract CI `35902437224` succeeded on that exact head.
- This assembled prerequisite opens Step 5 planning, not A4-I/A4-J evidence acceptance or the Step 6 gate.

**✅ Step 5 — P1 LOCALLY CLOSED; INTEGRATION PENDING**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | P1 — bounded Core decision/fact/bridge interface | A4-F/G/H accepted; historical assembled `main` `cc067ece4f3b699abbec8f7293daabd75a4ec545` | Nine-path aggregate `6bf530a8e1efda55703de8563b0435f1487baaa0fe8b0697c759aefca8f85fbc`; Meta FIX_RECHECK GREEN/PASS/ALLOWED (`op-f9afc522-e86b-4e1d-936c-6b5d7bdb4be3`) resolved `P1-SR-001`; Track B exact ACK_ONLY (`op-837be5c0-8ac5-400d-99a4-d26bd3b896f8`). Locally closed at `435fc126013e4b3c02a0925b4ea23e9bc19efcbc`, tree `efd86a2ebbd51b79f60e0f40a20d45920b5b754f`; publication/integration pending. |

Step 5-to-6 barrier note:
- P2 first consumed P1's separately reviewed local candidate and ACK_ONLY before closeout; the exact nine-path P1 bytes were then committed at `435fc126013e4b3c02a0925b4ea23e9bc19efcbc`. P2's later commit uses that actual parent. Meta governance remains outside both candidate write sets.

**✅ Step 6 — P2 LOCALLY CLOSED; INTEGRATION PENDING**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | P2 — versioned bounded F1 model and genuine local Refinery runner | P1 locally closed at `435fc126013e4b3c02a0925b4ea23e9bc19efcbc`, nine-path aggregate `6bf530a8e1efda55703de8563b0435f1487baaa0fe8b0697c759aefca8f85fbc` | Six-path aggregate `652f8abfe1bb140af7dd76ad9660024c964d6e77dfae879207b6fd690815dd45`; Meta FIX_RECHECK GREEN/PASS/ALLOWED (`op-a45abe67-d61c-47e8-ac50-a4f45fac82de`) resolved `P2-SR-001/002/003`; Track B exact ACK_ONLY (`op-bb40942d-de14-4f34-88d3-2f9e0eda94c3`). Locally closed at `59e2a42c0fbf84e9e1b311f299908e964803cf8a`, tree `0ffdb7fefccd1be9dcbbcc2dafb7cc04b55e4e72`; real pinned Refinery 13/13; publication/integration pending. |

Step 6-to-7 barrier note:
- Before commit, the accepted local composition was historical base `cc067ece4f3b699abbec8f7293daabd75a4ec545` plus 15 disjoint P1/P2 paths. Local Core 352/352, real Refinery 13/13, Brain 92/92, Brain smoke 31/31, Core smoke 32/32 and schema/fixtures 16/41 passed. The exact P1 → P2 → Step 7 commit ancestry is now `435fc126…` → `59e2a42c…` → `dc4f8fd…`; prior remote CI covered only the base SHA. No finished OSL-W4-B artifact entered fan-in; its prospective exact-integrated-SHA CI condition remains in force if such an artifact is later admitted.

**✅ Step 7 — BUNDLED TRACK E EVIDENCE LOCALLY CLOSED; INTEGRATION PENDING**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | A4-I, A4-J scoped evidence | P1 `435fc126…` and P2 `59e2a42c…` locally closed; accepted A4-F/G/H base | Four-path aggregate `3df6b3859cbbec6ff48a02f9703157e84de8506259a88ba66ad7b2a318e11048`; final Meta FIX_RECHECK GREEN/PASS/ALLOWED (`op-5ee9001e-a697-4fdd-9604-0489c0705b89`) resolved `STEP7-SR-001/002/003/004`; Track E exact ACK_ONLY (`op-cfab9c1f-fb70-4cd1-bbec-825ec29e892b`). Locally closed at `dc4f8fd57514dd6e48c1d871857812532ffe465f`, tree `379d688acf1c161ad9f5892b180f57369501052e`. Local real solver-to-Core 11/11; private report/manifest and 16 captures retained outside Git; `local_scoped_evidence_only`. Former INITIAL plan remains historically RED/blocked; publication/integration pending. |

Step 7-to-8 delivery note:
- Meta's three-file governance reconciliation and second read-only check precede the existing orchestrator's separately Owner-authorized scoped local governance commit. The orchestrator then verifies remote `main` and the complete branch diff, pushes the branch, obtains PR and required composition CI, merges with a merge commit and verifies exact `main` target CI. This delivery sequence does not dispatch or close the Step 8 Wave 4 gate.

**2026-10-03 scoped B/D delivery addendum — repair CLOSED LOCALLY;
AUTHORIZED / PENDING publication.**
Earlier Steps 5–7 delivery rows remain historical; PR #5 integrated those
ancestors at `cdce3bda4a75445e423c8ddd09b7f910b2afdaee`. B is accepted and
locally CLOSED at `a1a0982e874179ae2c1eab7cb22f3d521d21363d`; D at
`8c4caf674ddac6a053912f09ee83ce606ad3a2da`, parent B. Their closeouts stay closed.
The separate D portability repair is accepted and locally CLOSED at
`53e28060f443d72b28d43ee0941eb70a975aa3f9`, tree
`1fc4f4d476fb36ca1c3dddea39c941b826d55fe0`, following GREEN/PASS/ALLOWED and
exact ACK_ONLY. Its genuine original clean-LF failure and original unchanged-D
source table are historical; current D pins are the reviewed repaired bytes.
The existing local delivery candidate before this documentation reconciliation is
`2290e417530cafbd5b05948098a3d954ae018fa0`, tree
`22d98c8e9a0b7ef56476e6f7fc891f74ce9d406c`, preserving all accepted ancestry.
All 23 B pins remain unchanged; three-path D aggregate is
`9bffad6d3ae455d7f0e5d4c3adf9b2fa993cd8219e105cbec8ebea844d36e19f`.
The [public-safe B/D delivery note](Wave4-PreStep8-BD-Delivery-20261002.md)
pins historical/current candidates, review/ACK/closeout references, retained
LF/CRLF proof and orchestrator-reported actual local composition PASS, with
historical B proof limitations and D's offline-only boundary preserved.
Owner permits one new targeted three-path Meta documentation commit; Meta stops
after its commit/tree/source verification handoff. No other dirty work is imported.
The existing orchestrator alone handles authorized `feat/a4-i-j-evidence` push,
PR, candidate/composition CI, merge commit into `terekzoltan/RingFall` `main`
and exact-target CI, freshly rechecking the last supplied `main` `cdce3bda…`
before publication. Local composition PASS is not remote CI or target proof;
publication/integration/remote checks remain pending.
Owner's five-valid-record/bounded-own-context R0 criterion is accepted and locally
passed, including 153/153 filtered tests and four permitted empty contexts with
identity/load/projection/visibility evidence, not five actively deciding actors.
R0 exact-main admission and later Meta state assessment remain pending; no raw
assessment is imported or linked from this addendum.
All five unchecked outputs and five holds remain open; Step 8 is NOT_READY and
unopened. No lifecycle replay, product change, private evidence import, gate
acceptance, dependent unlock or Wave 5 dispatch is authorized by this addendum.

**⬜ Step 8 — WAVE 4 GATE UNOPENED**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | Wave 4 closeout | A4-I ✅ + A4-J evidence accepted | Decide whether Wave 5 memory/replay can start. |
### Optional parallel side-lanes

Wave 4 is the first real vertical, so parallelism must stay conservative.

- **OSL-W4-A — Track C adjacent Aster actor drafts**
  - prereq: A1 context stable
  - scope: A2/A4/A6/A9 mini role cards only
  - no production prompt changes until Meta accepts

- **OSL-W4-B — Track E Aster eval fixture draft**
  - prereq: action/tool schemas and Aster scenario assumptions
  - output: hidden leak / authority / tool misuse fixture notes
  - can be absorbed into Step 5

**Owner-approved prospective clarification (2026-09-21):** OSL-W4-B may run
as preparation-only Track E work in parallel with A4-G's independent lifecycle.
Its inputs must be frozen to the accepted A4-F boundary, the selected versioned
packet/trace/cost contracts, and the exact A4-H artifact shape that Meta admits
for preparation. A4-G and OSL-W4-B must each have a freshly verified target and
separately authorized worktree/write set; changing existing work metadata is not
proof that its directory binding changed. The side-lane may produce fixture
inventory, expected reject cases, an artifact/evidence matrix, and a verification
plan, but no production evidence verdict and no A4-I/A4-J completion claim may be
issued until the required producer outputs are accepted and frozen. Meta owns
fan-in and must prove the side-lane against one exact assembled candidate,
recording local checks, remote CI on its exact integrated SHA, and acceptance as
distinct facts. This clarification changes no current row status, lifecycle send,
schema, or product scope.

- **OSL-W4-C — Track A event timeline fixture prep**
  - prereq: event/state diff examples
  - output: UI assumptions only
  - no Unity truth logic

Avoid extra same-track forks here unless the Meta Coordinator has a clear merge plan. The Aster vertical is architecture-proving work.

### Wave gate

Wave 4 passes when Aster Heat Alarm runs end-to-end with L1 cognition, tool/crew execution, state diff, hard-gate smoke artifacts, and Aster F1 formal intervention gate evidence that agrees with Core authority validation for the scoped fixtures/artifacts.

### Hold conditions
- L1 can issue L2/L3 action
- LLM directly mutates state
- hidden thermal debt in L1 context
- tool/crew execution not traceable
- Aster F1 formal intervention gate silently accepts unsupported candidate facts or disagrees with Core without a blocking diagnostic

---

## Wave 5 — Memory/belief + visibility + eval/replay hard gates

**Wave goal:** Add the cognitive safety layer to Aster: claims, beliefs, rumors, visibility partitions, artifact replay, and hard evals.

**Primary value:** Prevent the first vertical from becoming untrustworthy as more agents are added.

**Primary owner(s):** Track C + Track E + Track B

**Secondary support:** Track D for cognition refs

### Mandatory outputs
- ⬜ ClaimRecord/MemoryUpdate storage
- ⬜ A1 belief update
- ⬜ public rumor minimal
- ⬜ positive memory examples or explicit not-yet-in-scope decision for rumor, belief, official_line, and withheld_item
- ⬜ visibility partition validation
- ⬜ F2 memory/visibility formal-gate expansion or explicit unsupported/no-hard-gate decision if F1 is not stable enough
- ⬜ hidden truth leak eval
- ⬜ rumor/fact contamination eval
- ⬜ artifact replay for Aster
- ⬜ cost/eval summary

### Sprint breakdown

#### Sprint W5-S1 — Memory contracts and A1 belief

**Owner priority:** Track C + Track B

Epics:
- ⬜ **M5-A** ClaimRecord/MemoryUpdate implementation — **Owner: Track B/C**
- ⬜ **M5-B** A1 maintenance-debt belief update — **Owner: Track C**
- ⬜ **M5-C** source refs/confidence validation — **Owner: Track E/B**

#### Sprint W5-S2 — Public rumor and visibility

**Owner priority:** Track C + Track E

Epics:
- ⬜ **M5-D** Utility coverup rumor/narrative state — **Owner: Track C**
- ⬜ **M5-E** VisibilityPartition eval — **Owner: Track E**
- ⬜ **M5-F** hidden truth leak regression case — **Owner: Track E**
- ⬜ **M5-J** F2 memory/visibility formal-gate expansion decision — **Owner: Track C/E/B**

#### Sprint W5-S3 — Artifact replay

**Owner priority:** Track E + Track B

Epics:
- ⬜ **M5-G** artifact replay runner for Aster — **Owner: Track E/B**
- ⬜ **M5-H** eval-only replay — **Owner: Track E**
- ⬜ **M5-I** Wave 5 review package — **Owner: Track E/Meta**

### Execution Steps

**⬜ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | M5-A core storage | Wave 4 ✅ | Implement minimal JSON/JSONL memory update path. |

**⬜ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C session | M5-B | M5-A draft accepted | Define belief update semantics for A1. |
| Track E session | M5-C | M5-A draft accepted | Add source/confidence validation scaffolding. |

**⬜ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C session | M5-D | M5-B ✅ | Add public rumor as rumor, not fact. |

**⬜ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | M5-E, M5-F, M5-J evidence | M5-D ✅ | Add VisibilityPartition and hidden truth leak checks; decide whether F2 memory/visibility formal-gate checks are hard, report-only, or explicitly unsupported for this wave. |

**⬜ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | M5-G, M5-H | Aster artifact bundle exists and M5-E/F ✅ | Replay saved Aster run and run eval-only checks. |

**⬜ Step 6**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | M5-I + Wave 5 gate | M5-G/H ✅ | Review whether Aster is safe enough to build L2 on top. |
### Optional parallel side-lanes

- **OSL-W5-A — Track A artifact replay loader prep**
  - prereq: Aster artifact bundle shape exists
  - output: loader/timeline implementation assumptions
  - no dependency on live sim

- **OSL-W5-B — Track D cost summary enhancement draft**
  - prereq: cost events exist
  - output: cost-by-lane/model summary shape
  - must not change model policy

- **OSL-W5-C — Track C relationship/identity example drafts**
  - prereq: ClaimRecord/MemoryUpdate shape accepted
  - output: example RelationshipEdge/IdentityDrift cases
  - not part of canonical behavior until reviewed
  - must also classify the C1-K Track C positive-memory-example concern for rumor, belief, official_line, and withheld_item as in-scope, not-yet-in-scope, or already resolved

Wave 5 carry-forward routes:
- Track C owns the C1-K positive memory example route if it was not closed in Wave 3. Positive examples for rumor, belief, official_line, and withheld_item must be added or explicitly judged not yet in scope before memory semantics are treated as complete.
- Track E owns the C1-K EvalEvent/eval-runner decision. Later eval/replay schema and runtime artifact validation gates must decide whether EvalEvent is required before implementing eval-runner or replay evidence expansion.
- Track C/E/B own the F2 memory/visibility formal-family decision. If it is implemented, it must classify rumor, belief, official_line, withheld_item, fact, hidden visibility, and source-ref relationships with a no-overclaim matrix before canonical memory claims.

Memory/replay work is subtle. Do not run side-lanes that alter claim semantics without Meta and Track E review.

### Wave gate

Wave 5 passes when Aster artifact replay works, memory/visibility hard gates pass, and the F2 memory/visibility formal-family decision is accepted as hard, report-only, or explicitly unsupported/not-yet-in-scope.

### Hold conditions
- rumor stored as fact
- memory update lacks source refs
- hidden truth leak
- artifact replay cannot reproduce downstream effects
- role/memory implementation proceeds without resolving or explicitly deferring the C1-K positive memory example concern
- memory/visibility formal-gate expansion treats natural-language truth or unmodeled claim graph semantics as formally validated

---

## Wave 6 — L2 institution verticals

**Wave goal:** Add embodied institutions, starting with Utility Board and Bio-Life Directorate, then skeletons for the rest of the FP1 L2 set.

**Primary value:** Prove L2 is not a neutral summary layer but an institutional decision/distortion layer.

**Primary owner(s):** Track C + Track B + Track D + Track E

**Secondary support:** Track A may prepare institution inspector against artifacts

### Mandatory outputs
- ⬜ InstitutionProfile/Seat/Dashboard
- ⬜ InstitutionBrief/Order/WithholdingRecord/EscalationRequest
- ⬜ F3 institution-order formal intervention gate for bounded L2 order/withholding/escalation surfaces, hard only after Utility Board fixtures and Core differential evidence exist
- ⬜ Utility Board full vertical
- ⬜ Bio-Life Directorate vertical
- ⬜ Dock/Warden/Security/Ration/House skeletons
- ⬜ InterInstitutionMessage minimal

### Sprint breakdown

#### Sprint W6-S1 — Utility Board full vertical

**Owner priority:** Track C/B/D/E

Epics:
- ⬜ **L6-A** Utility Board profile/seats/dashboard — **Owner: Track B/C**
- ⬜ **L6-B** L2 seat packets + chair synthesis — **Owner: Track C/D**
- ⬜ **L6-C** WithholdingRecord and InstitutionOrder execution — **Owner: Track B/C**
- ⬜ **L6-L** F3 institution-order formal intervention gate — **Owner: Track B/E/C**
- ⬜ **L6-D** Utility L2 eval — **Owner: Track E**

#### Sprint W6-S2 — Bio-Life Directorate vertical

**Owner priority:** Track C/B/D/E

Epics:
- ⬜ **L6-E** Vireo symptom/bio data and actors — **Owner: Track B/C**
- ⬜ **L6-F** Bio-Life seat/chair packets — **Owner: Track C/D**
- ⬜ **L6-G** quarantine/health advisory scoped actions — **Owner: Track B**
- ⬜ **L6-H** rumor/fact eval for symptom cluster — **Owner: Track E**

#### Sprint W6-S3 — Core L2 skeleton set

**Owner priority:** Track B/C

Epics:
- ⬜ **L6-I** Dock/Warden/Security/Ration/House profiles load — **Owner: Track B/C**
- ⬜ **L6-J** InterInstitutionMessage / conflict artifact minimal — **Owner: Track B**
- ⬜ **L6-K** L2 cross-track review — **Owner: Meta + E**

### Execution Steps

**⬜ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | L6-A contracts/state side | Wave 5 ✅ | Add institution profile/dashboard state. |
| Track C session | L6-A/L6-B semantics | Wave 5 ✅ | Define Utility Board stance and seat packet prompts. |

**⬜ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | Utility L2 runtime integration | Utility prompt/schema handoff accepted | Run L2 seat/chair lane through brain. |
| Track B session | L6-C, L6-L draft | L6-A ✅ | Execute InstitutionOrder/WithholdingRecord artifacts and draft the F3 institution-order formal gate for bounded authority/withholding/escalation checks. |

**⬜ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | L6-D, L6-L evidence | L6-B/C ✅ | Check no neutral summary collapse / no omniscient dashboard; compare F3 formal verdicts against Core authority/eval verdicts if F3 is active. |

**⬜ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B/C sessions | L6-E | Utility vertical stable | Build Vireo/Bio-Life data, actors, and symptom-cluster state. |

**⬜ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C/D session | L6-F | L6-E ✅ | Run Bio-Life seat/chair packet path. |
| Track B session | L6-G | L6-E ✅ | Implement scoped quarantine/health advisory actions. |

**⬜ Step 6**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | L6-H | L6-F/G ✅ | Run rumor/fact and quarantine authority evals. |

**⬜ Step 7**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B/C session | L6-I, L6-J | Utility+Bio stable | Add remaining L2 skeletons and inter-institution message. |

**⬜ Step 8**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | L6-K + Wave 6 gate | L6-I/J ✅ | Confirm L2 core set readiness for L3/Black Seam. |
### Optional parallel side-lanes

These are useful but must not hide dependencies.

- **OSL-W6-A — Bio-Life preparation during Utility Board implementation**
  - may start after Utility Board L2 contract/state shape is accepted
  - Track C drafts Bio-Life role/seat stances
  - Track B may add Vireo data stubs
  - runtime integration waits until Utility Board L2 path is stable

- **OSL-W6-B — Track A institution inspector mock**
  - prereq: InstitutionBrief/Order examples exist
  - output: UI view-model assumptions
  - no Unity truth ownership

- **OSL-W6-C — Track E L2 behavior eval draft**
  - prereq: Utility Board seat output examples
  - output: neutral-summary/villain-collapse/dash-omniscience checks

The main numbered steps still control readiness. Bio-Life runtime work should not leap ahead of Utility Board proof.

### Wave gate

Wave 6 passes when Utility Board and Bio-Life verticals work, all 7 L2 institutions exist at least as loadable skeletons, and any active F3 institution-order formal gate has no Core/Refinery drift or unsupported silent accepts.

### Hold conditions
- L2 gets true hidden state
- L2 emits L3 authority
- no withholding trace
- L2 outputs all neutral/generic
- Bio symptom cluster becomes pathogen fact prematurely
- L2 formal gate validates institution/world behavior beyond the bounded order/withholding/escalation family

---

## Wave 7 — L3 Council/Doctrine + Black Seam Protocol Access

**Wave goal:** Implement L3 Council/Doctrine and demonstrate it through Black Seam controlled protocol access.

**Primary value:** Prove macro doctrine, emergency powers, Charter constraints, and Deepworks escalation without micromanagement.

**Primary owner(s):** Track C + Track B + Track D + Track E

**Secondary support:** Track A may prepare Council Inspector

### Mandatory outputs
- ⬜ DoctrineState
- ⬜ EmergencyPowersLedger
- ⬜ CouncilSeatPacket
- ⬜ CouncilChairSynthesis
- ⬜ CharterAuditPacket
- ⬜ CouncilDoctrinePacket/NoActionPacket
- ⬜ F4 council-doctrine formal intervention gate for macro-only doctrine/emergency decisions
- ⬜ Black Seam state/actors
- ⬜ Deepworks Warden vertical
- ⬜ Demo C L3 decision

### Sprint breakdown

#### Sprint W7-S1 — L3 contract/state foundation

**Owner priority:** Track B + Track C

Epics:
- ⬜ **G7-A** DoctrineState / EmergencyPowersLedger — **Owner: Track B**
- ⬜ **G7-B** Council packet schemas and validators — **Owner: Track B**
- ⬜ **G7-C** 7 L3 seat stances/prompts — **Owner: Track C**

#### Sprint W7-S2 — Black Seam/Warden path

**Owner priority:** Track B/C/D

Epics:
- ⬜ **G7-D** Black Seam scenario data and actors — **Owner: Track B/C**
- ⬜ **G7-E** Deepworks Warden Desk full vertical — **Owner: Track C/D/B**
- ⬜ **G7-F** Security/Archive access interplay — **Owner: Track B/C**

#### Sprint W7-S3 — Council decision vertical

**Owner priority:** Track C/D/E/B

Epics:
- ⬜ **G7-G** L3 seat calls + chair synthesis — **Owner: Track C/D**
- ⬜ **G7-H** Charter Auditor and sunset eval — **Owner: Track C/E**
- ⬜ **G7-K** F4 council-doctrine formal intervention gate — **Owner: Track B/E/C**
- ⬜ **G7-I** Controlled excerpt access decision effects — **Owner: Track B**
- ⬜ **G7-J** L3 review package — **Owner: Track E/Meta**

### Execution Steps

**⬜ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | G7-A, G7-B | Wave 6 ✅ | Add doctrine/emergency/council contracts and validators. |
| Track C session | G7-C | Council doc available | Draft seat stances; enforce no micromanagement. |

**⬜ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B/C sessions | G7-D | G7-A/B/C draft accepted | Add Black Seam scenario data and actors. |

**⬜ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C/D/B sessions | G7-E, G7-F | G7-D ✅ | Build Warden Desk and Security/Archive access path. |

**⬜ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | G7-G runtime | G7-C ✅ and model lanes ready | Run L3 calls via brain. |

**⬜ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E/C session | G7-H, G7-K evidence | G7-G ✅ | Evaluate sunset/Charter/no-micromanagement; run F4 formal-gate evidence if active; refine Charter prompt if needed. |

**⬜ Step 6**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B session | G7-I, G7-K mapper/core comparison | G7-G/H ✅ | Apply controlled excerpt access effects through core only after F4 formal/core verdicts agree or unsupported surfaces are blocked. |

**⬜ Step 7**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E + Meta | G7-J + Wave 7 gate | Demo C artifacts | Gate L3 vertical. |
### Optional parallel side-lanes

Wave 7 has good parallelism potential because L3 prompt law, Black Seam data and L3 evals can be drafted independently.

- **OSL-W7-A — Track C generic L3 prompt law**
  - prereq: Council/Doctrine doc and L3 packet schemas
  - output: seat stance/prompt-law draft
  - should stay generic, not overfit to Black Seam

- **OSL-W7-B — Track B/C Black Seam data prep**
  - prereq: Wave 6 L2 skeletons and Deepworks/Warden docs
  - output: Black Seam actor/location/hidden-seed data draft
  - must not force L3 model behavior

- **OSL-W7-C — Track E L3 eval skeleton**
  - prereq: CouncilDoctrinePacket and CharterAuditPacket schemas
  - output: no-micromanagement, sunset condition and Charter flag checks

- **OSL-W7-D — Track A council inspector concept**
  - prereq: L3 output examples
  - output: UI concept only, no implementation dependency

Meta must merge these before the final Black Seam L3 vertical gate.

### Wave gate

Wave 7 passes when Black Seam Protocol Access produces a valid L3 council decision with Charter conditions, no local micromanagement, and F4 council-doctrine formal-gate evidence for bounded macro-only doctrine/emergency checks.

### Hold conditions
- L3 orders local repair/crew action
- emergency measure lacks sunset
- Deepworks hidden truth leaks
- Charter ignored
- Qwen/model-bakeoff reopened without Meta decision
- F4 formal model validates local repair/crew actions or other non-macro surfaces

---

## Wave 8 — Cross-institution scenarios: Morrow, Ration, House

**Wave goal:** Complete the remaining FP1 demo set and demonstrate cross-institution conflict, resource tension, convoy autonomy, public narrative, and light merit-house dynamics.

**Primary value:** Show Ringfall as a system of coupled institutions, not isolated demos.

**Primary owner(s):** All tracks

**Secondary support:** Scenario/Analyst lane optional

### Mandatory outputs
- ⬜ Morrow Chain Manifest Fracture
- ⬜ Ration Office vertical
- ⬜ Dock/Convoy Operations vertical
- ⬜ House Cerulean lightweight vertical
- ⬜ cross-institution conflict artifact
- ⬜ five demo headless run set

### Sprint breakdown

#### Sprint W8-S1 — Morrow/Dock/Ration logistics

**Owner priority:** Track B/C/D/E

Epics:
- ⬜ **X8-A** Dock/Convoy Operations scenario data — **Owner: Track B/C**
- ⬜ **X8-B** Dock manifest discrepancy path — **Owner: Track B/C**
- ⬜ **X8-C** Ration Office supply pressure — **Owner: Track B/C**
- ⬜ **X8-D** InterInstitution conflict artifact — **Owner: Track B/E**

#### Sprint W8-S2 — House Cerulean lightweight vertical

**Owner priority:** Track C/B/E

Epics:
- ⬜ **X8-E** House actor/context data — **Owner: Track C/B**
- ⬜ **X8-F** House Command minimal L2 cycle — **Owner: Track C/D**
- ⬜ **X8-G** patronage/public resentment memory/narrative — **Owner: Track C/E**

#### Sprint W8-S3 — Five-demo run set

**Owner priority:** Meta + E + all

Epics:
- ⬜ **X8-H** Run demos A/B/C/D/E — **Owner: Track E**
- ⬜ **X8-I** scenario summaries/cascade notes — **Owner: Track E/Meta**
- ⬜ **X8-J** cross-demo review — **Owner: Meta**

### Execution Steps

**⬜ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track B/C sessions | X8-A, X8-B, X8-C | Wave 7 ✅ or L2 stable | Build Morrow/Ration data and actions. |
| Track E session | X8-D eval shape | schemas ready | Ensure conflict artifact is reviewable. |

**⬜ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C/B sessions | X8-E | Wave 6 L2 skeletons | Add House Cerulean actor/context data only. |

**⬜ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track C/D session | X8-F | X8-E ✅ | Add House Command minimal L2 cycle. |

**⬜ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E/C session | X8-G | X8-F ✅ | Check patronage rumor remains systemic, not free roleplay. |

**⬜ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | X8-H, X8-I | A/B/C/D/E runnable | Run and summarize demo set. |

**⬜ Step 6**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | X8-J + Wave 8 gate | X8-H/I ✅ | Decide if FP1 canonical hardening can begin. |
### Optional parallel side-lanes

Wave 8 is the strongest safe parallelization zone.

- **OSL-W8-A — Morrow/Ration logistics lane**
  - Track B/C/D focus on Dock/Convoy Operations, Ration Office, manifest discrepancy and resource conflict
  - produces Demo D artifacts

- **OSL-W8-B — House Cerulean lightweight lane**
  - Track C/B focus on House actor/context data and House Command minimal L2 cycle
  - produces Demo E artifacts
  - must keep House secondary and not expand academy systems

- **OSL-W8-C — Track E cross-institution eval lane**
  - builds conflict artifact checks, resource conservation checks and public narrative checks
  - can run while Demo D/E implementation proceeds if schemas are stable

This is the first wave where same-wave multi-lane execution is strongly recommended if session capacity exists. Meta must still merge outputs before the five-demo run set.

### Wave gate

Wave 8 passes when all five FP1 demos run headlessly with artifact bundles and no critical hard-gate failures.

### Hold conditions
- resource conservation broken
- cross-institution conflict not artifacted
- House dominates scope
- public narrative missing
- demos feel disconnected from same world

---

## Wave 9 — FP1 canonical hardening

**Wave goal:** Convert working demos into a credible FP1 headless canonical build with strict run modes, replay, eval, cost, and manual review.

**Primary value:** Separate believable prototype from canonical evidence.

**Primary owner(s):** Track E + Meta

**Secondary support:** all tracks fix findings

### Mandatory outputs
- ⬜ canonical/dev cheap mode separation
- ⬜ hard gate eval suite
- ⬜ EvalEvent/eval-runner expansion decision before runtime eval evidence broadens beyond EvalSummary
- ⬜ artifact replay for Aster/Vireo/Black Seam
- ⬜ cost summary by lane/model
- ⬜ manual findings-first review package
- ⬜ FP1 headless gate report

### Sprint breakdown

#### Sprint W9-S1 — Run mode and eval hardening

**Owner priority:** Track E/D/B

Epics:
- ⬜ **H9-A** manifest run_mode enforcement — **Owner: Track E/B**
- ⬜ **H9-B** hard gate evals complete — **Owner: Track E**
- ⬜ **H9-C** model/cost summary by lane/model — **Owner: Track D/E**

#### Sprint W9-S2 — Replay and regression

**Owner priority:** Track E/B

Epics:
- ⬜ **H9-D** artifact replay for Aster/Vireo/Black Seam — **Owner: Track E/B**
- ⬜ **H9-E** deterministic core replay for Aster — **Owner: Track E/B**
- ⬜ **H9-F** scenario regression notes — **Owner: Track E**

#### Sprint W9-S3 — Manual gate

**Owner priority:** Meta + all

Epics:
- ⬜ **H9-G** findings-first review package — **Owner: Track E/Meta**
- ⬜ **H9-H** fix-forward plan for findings — **Owner: all**
- ⬜ **H9-I** FP1 headless gate decision — **Owner: Meta**

### Execution Steps

**⬜ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E/D/B sessions | H9-A, H9-B, H9-C | Wave 8 ✅ | Lock run mode, eval, cost evidence. This is a coordinated multi-track hardening step. |

**⬜ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E/B sessions | H9-D, H9-E, H9-F | H9-A/B ✅ | Replay and regression evidence. |

**⬜ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E + Meta | H9-G | H9-D/E ✅ | Prepare findings-first review. |

**⬜ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| All relevant tracks | H9-H | review findings | Fix blockers only; Meta assigns exact track based on finding. |

**⬜ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator session | H9-I + Wave 9 gate | blocking findings resolved or accepted | Gate FP1 headless canonical. |
### Optional parallel side-lanes

Wave 9 can benefit from controlled Track E forks because hardening work is naturally separable.

- **OSL-W9-A — Track E replay/regression fork**
  - artifact replay, deterministic core replay, regression comparison

- **OSL-W9-B — Track E cost/model-policy fork**
  - cost summaries, DeepSeek escalation counts, free quota usage, retry/fallback reports

- **OSL-W9-C — Track E hidden leak / authority fork**
  - E1/E2/E3 checks, hidden truth leak review, authority violation review

- **OSL-W9-D — Meta review synthesis**
  - not a forked implementation lane
  - absorbs all Track E fork outputs into one findings-first gate

Use same-track forks here only if there are enough artifacts to justify them. Every fork must return a clean findings summary and not independently declare the gate.

### Wave gate

Wave 9 passes when core FP1 demos are canonical-evaluable, replayable, cost-accounted, and manually reviewed with pass/pass_with_warnings.

### Hold conditions
- hidden leak
- authority violation
- unreplayable canonical run
- cost unbounded
- dev cheap mislabeled as canonical
- eval/replay hardening expands runtime evidence while leaving the C1-K EvalEvent/eval-runner decision unclassified

---

## Wave 10 — Unity observer FP1

**Wave goal:** Build Unity artifact observer capable of loading and inspecting saved FP1 run bundles without owning truth.

**Primary value:** Make Ringfall visible, legible, and portfolio-showable without compromising the headless artifact truth.

**Primary owner(s):** Track A

**Secondary support:** Track B/E provide artifacts; Track C/D provide view fields

### Mandatory outputs
- ⬜ Unity project skeleton
- ⬜ artifact loader
- ⬜ run manifest view
- ⬜ event timeline/feed
- ⬜ sector/ring placeholder map
- ⬜ actor/institution/council inspectors
- ⬜ eval/cost panel
- ⬜ truth/perception toggle basic

### Sprint breakdown

#### Sprint W10-S1 — Unity shell and artifact loader

**Owner priority:** Track A

Epics:
- ⬜ **U10-A** Unity project skeleton — **Owner: Track A**
- ⬜ **U10-B** RunManifest/EventLog loader — **Owner: Track A**
- ⬜ **U10-C** basic app/top bar state — **Owner: Track A**

#### Sprint W10-S2 — Timeline, map, inspectors

**Owner priority:** Track A + B/E

Epics:
- ⬜ **U10-D** timeline/event feed — **Owner: Track A**
- ⬜ **U10-E** Aster/Vireo/Morrow/Black Seam/House map nodes — **Owner: Track A**
- ⬜ **U10-F** actor/institution/council inspectors — **Owner: Track A**

#### Sprint W10-S3 — Eval/cost and view modes

**Owner priority:** Track A + E

Epics:
- ⬜ **U10-G** eval/cost panel — **Owner: Track A/E**
- ⬜ **U10-H** Truth vs Actor/Public/Institution mode labels — **Owner: Track A**
- ⬜ **U10-I** observer review — **Owner: Meta/E/A**

### Execution Steps

**⬜ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track A session | U10-A, U10-B, U10-C | stable manifest/event artifacts | Create artifact-reader shell; no live sim dependency. |

**⬜ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track A session | U10-D, U10-E | U10-B ✅ | Add timeline and map placeholders. |

**⬜ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track A session | U10-F | actor/institution/council summaries available | Add inspectors with raw JSON dev tab optional. |

**⬜ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track A/E sessions | U10-G, U10-H | eval/cost summaries available and U10-F ✅ | Surface gate/cost and truth/perception boundary. |

**⬜ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta + Track E | U10-I + Wave 10 gate | saved FP1 run loads | Review observer for legibility and truth safety. |
### Optional parallel side-lanes

Unity observer can be parallelized after artifact contracts are stable.

- **OSL-W10-A — Track A artifact loader + timeline**
  - owns manifest/event loading and replay clock

- **OSL-W10-B — Track A inspectors**
  - owns actor/institution/council/event inspector panels
  - depends on summary/artifact shapes, not live sim

- **OSL-W10-C — Track A overlays/map**
  - owns sector nodes, marker system and basic overlays

- **OSL-W10-D — Track E UI truth-safety review**
  - checks hidden/visible distinction and eval/cost display

This is a good place for same-track Track A forks, but only after Track A defines scene/prefab/viewmodel ownership to avoid Unity merge conflicts.

### Wave gate

Wave 10 passes when Unity loads a saved FP1 run, shows timeline/inspectors/eval/cost, and clearly separates truth/perception views.

### Hold conditions
- Unity invents truth
- hidden truth unlabeled
- no timeline/inspector
- pretty UI but no trace breadcrumbs

---

## Wave 11 — Remote-run readiness and demo packaging

**Wave goal:** Prepare simple remote run workflow, artifact packaging, sanitized demo export, and curated FP1 run bundle.

**Primary value:** Make Ringfall practical to run beyond a local dev shell and safe to show in curated form.

**Primary owner(s):** Track D + Track E + Meta

**Secondary support:** Track A for demo load

### Mandatory outputs
- ⬜ remote README/scripts
- ⬜ artifact packaging script
- ⬜ public/demo export script
- ⬜ curated FP1 run bundle
- ⬜ cost/eval report
- ⬜ Unity demo load path
- ⬜ sanitization checks

### Sprint breakdown

#### Sprint W11-S1 — Remote run basics

**Owner priority:** Track D

Epics:
- ⬜ **P11-A** remote README and env instructions — **Owner: Track D**
- ⬜ **P11-B** headless run script — **Owner: Track D/B**
- ⬜ **P11-C** artifact path/config snapshot guidance — **Owner: Track D/E**

#### Sprint W11-S2 — Packaging and sanitization

**Owner priority:** Track E + Meta

Epics:
- ⬜ **P11-D** artifact bundle validator/exporter — **Owner: Track E**
- ⬜ **P11-E** public/private sanitization checklist — **Owner: Meta/E/D**
- ⬜ **P11-F** curated run selection criteria — **Owner: Meta/E**

#### Sprint W11-S3 — Demo load and gate

**Owner priority:** Track A/E/Meta

Epics:
- ⬜ **P11-G** Unity loads exported bundle — **Owner: Track A**
- ⬜ **P11-H** final demo cost/eval report — **Owner: Track E**
- ⬜ **P11-I** Wave 11 gate — **Owner: Meta**

### Execution Steps

**⬜ Step 1**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track D session | P11-A, P11-B, P11-C | FP1 headless stable | Keep remote simple: single VM/scripts/env; no Kubernetes. |

**⬜ Step 2**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track E session | P11-D | valid artifact bundles | Package/export tooling. |

**⬜ Step 3**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta/E/D | P11-E, P11-F | P11-D ✅ | Sanitize and choose curated evidence-backed run. |

**⬜ Step 4**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Track A session | P11-G | exported bundle | Unity can load demo. |
| Track E session | P11-H | curated run selected | Cost/eval report. |

**⬜ Step 5**

| Session | Epic(s) | Prereq | Notes |
|---|---|---|---|
| Meta Coordinator | P11-I + Wave 11 gate | P11-G/H ✅ | Declare remote/demo readiness. |
### Optional parallel side-lanes

- **OSL-W11-A — Track D remote script lane**
  - simple VM scripts, env config, no Kubernetes

- **OSL-W11-B — Track E export/evidence lane**
  - artifact packaging, eval/cost report, replay verification

- **OSL-W11-C — Track A demo-load lane**
  - Unity loads exported bundle and verifies public/demo viewer path

- **OSL-W11-D — Meta public/private claim review**
  - checks sanitized export and portfolio claims

Parallelism is useful here because remote, export and observer packaging are separate surfaces, but the final demo readiness gate must be one Meta synthesis.

### Wave gate

Wave 11 passes when a curated sanitized FP1 run can be packaged, validated, loaded by Unity, and explained with cost/eval evidence.

### Hold conditions
- secrets/private prompts leaked
- artifact bundle invalid
- remote run docs missing
- Unity cannot load export
- public claims exceed artifact evidence


---

# 10. Wave and sprint matrix

| Wave | Sprint count | Primary track(s) | First unblock | Closeout evidence |
|---|---:|---|---|---|
| Wave 0 | 3 | Meta/B | repo skeleton | docs + README + configs |
| Wave 1 | 4 | B/E | schemas | schema smoke + examples |
| Wave 1.5 | 2 | Meta/E | schema checker | contract CI + CI policy slots |
| Wave 2 | 3 | B | C# solution | deterministic no-LLM run |
| Wave 3 | 3 | D/C | model policy/mock | cognition trace |
| Wave 4 | 3 | B/C/D/E | Aster context | L1 action/tool/crew vertical + F1 formal gate |
| Wave 5 | 3 | C/E/B | memory contracts | artifact replay + hard gates + F2 decision |
| Wave 6 | 3 | C/B/D/E | Utility Board | L2 Utility/Bio vertical + F3 evidence if active |
| Wave 7 | 3 | C/B/D/E | doctrine contracts | Black Seam L3 decision + F4 evidence |
| Wave 8 | 3 | all | Morrow/Ration/House data | five-demo headless set |
| Wave 9 | 3 | E/Meta | eval hardening | FP1 canonical gate |
| Wave 10 | 3 | A | artifact loader | Unity observer loads FP1 |
| Wave 11 | 3 | D/E/Meta | remote scripts | curated demo package |

## Controlled parallelism summary

The main numbered steps remain the canonical next-action flow. Optional side-lanes are capacity accelerators.

Best side-lane zones:

| Zone | Recommended parallelism | Why it is safe |
|---|---|---|
| Wave 2/3 | Track B core + Track D brain skeleton + Track E eval skeleton + Track A loader planning + Track B/E formal-gate spike planning | separate folders, contracts already gated, formal spike is design-only |
| Wave 6 | Bio-Life prep while Utility Board runtime stabilizes | prep only; runtime waits for Utility proof |
| Wave 7 | L3 prompt law + Black Seam data + L3 eval skeleton | independent surfaces, merged before L3 vertical |
| Wave 8 | Morrow/Ration and House lanes | strongest safe feature parallelism |
| Wave 9 | Track E replay/cost/hidden-leak forks | review/eval work naturally separable |
| Wave 10 | Track A loader/inspectors/overlays forks | safe after artifact contracts stable |
| Wave 11 | remote/export/demo-load lanes | separate packaging surfaces |

Weak side-lane zones:

| Zone | Why not aggressively parallelize |
|---|---|
| Wave 0 | small and source-of-truth sensitive |
| Wave 1 | shared contract authoring is collision-prone |
| Wave 4 | first architecture-proving L1 vertical |
| Wave 5 | memory/visibility/replay semantics are subtle |


---

# 11. Hero vertical unlock order

## Hero 1 — Aster Heat Alarm

Unlocks:
- L1 actor context
- tool/action/work order path
- hidden thermal debt
- action trace/state diff
- first memory and replay path

Must be real before L2 expansion becomes credible.

## Hero 2 — Vireo Symptom Cluster

Unlocks:
- symptom vs pathogen distinction
- public rumor / official line tension
- Bio-Life Directorate
- quarantine authority
- truth policy pressure

Must be real before claiming public-health and rumor systems work.

## Hero 3 — Black Seam Protocol Access

Unlocks:
- Deepworks secrecy
- Warden withholding
- Security suspicion
- L3 Council/Doctrine
- Charter Auditor

Must be real before claiming L3 governance works.

## Hero 4 — Morrow Manifest Fracture

Unlocks:
- convoy logistics
- manifest discrepancy
- ration/utility/bio cross-institution conflict
- mobile-vs-static legitimacy tension

## Hero 5 — House Cerulean Patronage Pressure

Unlocks:
- lightweight merit-house layer
- patronage and public resentment
- academy/prestige dynamics without making Ringfall a school sim

---

# 12. Decision policy for orchestration patterns

## Early default

Use simple explicit orchestration:

```text
Meta Coordinator plans
Track sessions implement
Track E reviews
Meta gates
```

Do not introduce autonomous session-to-session automation yet.

## Practical rule

A workflow optimization is allowed only if it:

- preserves artifacts,
- preserves review/gate visibility,
- does not bypass Meta source-of-truth,
- does not require FAL runtime for Ringfall V1.

## Optional side-lane policy

Optional side-lanes are allowed when they improve throughput without making the numbered step ambiguous.

Meta must track:

- side-lane id,
- owning track/session,
- exact scope,
- prerequisite state,
- expected output,
- merge-back rule,
- whether it can be discarded without blocking the main path.

A side-lane must never be treated as silently accepted. It returns to Meta through a `FORK MERGE`-style brief.

## Future FAL insertion

FAL can later review Ringfall artifacts or orchestrate track handoffs.  
Ringfall must first produce stable artifacts independently.

---

# 13. Immediate next execution order

## Current frontier

Historical scope of the recap below: its final "No push or remote Actions run
occurred" statement refers only to the CI15-G local closeout, as do the
CI15-G entries earlier in this document. Subsequent repair publication and
successful remote CI are recorded in the publication update at the top.

The project is post-Wave-3 closeout. Wave 0 repo/docs bootstrap is closed with a 2026-06-14 **PASS** gate, Wave 1 contract/artifact spine is accepted through W1-S7/C1-K, and Wave 1.5 contract CI readiness is accepted through CI15-A/B/C/D/E/F plus closed CI15-G Core/Brain runtime-CI activation. Wave 2 and Wave 3 are accepted through their Meta closeout gates. Wave 4 Steps 1-3 are accepted and operationally closed: A4-A at `e08ede472e192169968ac60aa572e49797e0628a`, A4-B/A4-C at `8bc8707a52cabc7403f2376a47635faa269660d4`, A4-F/A4-J report-only draft at `6db0be11ff526196b81963fee72f01380e923b59`, A4-D at `f192a2d0fbdc56289ab8b812df714bfc72ab0883`, and A4-E at `9a90c4ed6ccebb88c82c02ffb2e66875f59245e9`. Wave 4 Step 4 A4-G/H is accepted and integrated at `cc067ece4f3b699abbec8f7293daabd75a4ec545`. The former Track E A4-I/A4-J INITIAL plan was reviewed RED and remains historically blocked; later Step 5 P1, Step 6 P2 and bundled Step 7 A4-I/A4-J scoped differential evidence were separately accepted and locally closed at `435fc126013e4b3c02a0925b4ea23e9bc19efcbc`, `59e2a42c0fbf84e9e1b311f299908e964803cf8a` and `dc4f8fd57514dd6e48c1d871857812532ffe465f`. Branch publication and integrated-SHA checks remain pending; the Wave 4 gate remains unopened. CI15-G is closed under `.github/workflows/runtime-ci.yml#d3ea9da19eac8504d788b3478c6bfbf08714ee1162e86d0860baa5a69227b994`, `GREEN`, exact `ACK_ONLY`, and implementation commit `1f6d036d2d0dd2f214f2190aec166340b14c967b`. `unity-client-ci` and `scenario-replay-ci` remain blocked. No push or remote Actions run occurred *during CI15-G local closeout*, and CI15-G did not absorb A4 candidate ownership.

The target-side MetaOps source-of-truth sync lane is complete. `RF-STATUS-SYNC-01` aligned post-Wave-0 status/frontier docs, and `RF-GUARDRAIL-SYNC-01` aligned the Design Canon guardrail summary with the Risk Register G1-G10 list. The separate Wave 1 planning brief is present at `docs/plans/Ringfall-Wave1-Planning-Brief-v01.md`; W1-S1 through W1-S7 are accepted, and `docs/plans/W1-S7-C1-K-Contract-Handoff-Review-Packet.md` is the shared Wave 1 handoff/gate artifact for the transition into Wave 1.5 and later Wave 2 planning.

## Immediate sequence

1. `CI15-A` is accepted in `docs/plans/Wave-1.5-CI15-A-CI-Readiness-Contract.md`: RingFall's official contract-CI scope and local verify contract are defined.
2. `CI15-B` is accepted: `.github/workflows/contract-ci.yml` runs the contract schema checker on push/PR.
3. `CI15-C` is accepted: the contract workflow hygiene guard and durable proof script protect the accepted contract CI workflow.
4. `CI15-D` is accepted: future runtime CI lane names are recorded as blocked slots until their runtime surfaces exist.
5. `CI15-E` is accepted: coverage is report-only/later only and not a hard threshold before stable runtime modules and representative test corpus evidence exist.
6. `CI15-F` is accepted: the future `formal-intervention-ci` lane is recorded but blocked until a named Refinery family has fixtures, bridge/core differential checks, and explicit unsupported-surface handling.
7. The Wave 1.5 closeout gate is accepted: Wave 2 planning may proceed with contract CI in place and no explicit CI-debt exception.
8. Wave 2 `K2-A` / `K2-B` is accepted: the first C# solution/projects and headless CLI skeleton exist without brain/provider/Unity references.
9. Wave 2 `K2-C` / `K2-D` / `K2-E` is accepted: the first deterministic internal state subset and scenario loader exist without provider/brain/Unity/refinery scope.
10. Wave 2 `K2-F` / `K2-G` is accepted: deterministic T0 Aster heat-alarm behavior and core artifact writers exist.
11. Wave 2 `K2-H` is accepted: Track E validates the generated core artifact bundle against public schemas and internal smoke rules.
12. The Wave 2 closeout gate is accepted: Wave 3 may begin with the core still independent of brain/provider/Unity/Refinery runtime dependencies.
13. Wave 3 `B3-A` / `B3-B` is accepted: the first Python brain package/CLI skeleton and local JSON model-policy loader exist without provider/API calls, credentials, Core mutation, Unity/client work, schema changes, CI activation, prompt runtime, trace/cost writer, or Refinery/solver runtime.
14. Wave 3 `B3-C` / `B3-D` / `B3-F` is accepted: deterministic mock `AvatarPulsePacket` output, strict schema validation, and non-runtime L1 pulse context boundaries exist without real provider/API calls, Core mutation, schema changes, CI activation, prompt runtime loader, trace/cost writer, or hidden truth in actor-authored sample output.
15. Wave 3 `B3-E` / `B3-G` is accepted: shell-only OpenRouter env validation and deterministic dev/mock cognition trace + cost event artifacts exist without real provider/API calls, raw credential output, `.env` loading, schema changes, prompt runtime loader, model-policy OpenRouter lane, Core mutation, CI activation, or default generated run artifacts.
16. Wave 3 `B3-H` is accepted: Track E validates the deterministic dev/mock packet, cognition trace, and cost event bundle against public schemas plus bounded semantic, evidence-integrity, hidden-truth, direct-mutation, and L1 smoke rules without changing runtime or contract ownership.
17. The Wave 3 Meta closeout gate is accepted: the cognition path emits strict packet/trace/cost evidence only, cannot mutate Core state, and preserves all provider, schema, prompt-runtime, CI, Unity/client, Refinery, and canonical-evidence deferrals.
18. Wave 4 `A4-A` is accepted and operationally closed at commit `e08ede472e192169968ac60aa572e49797e0628a`.
19. Wave 4 `A4-B` / `A4-C` is accepted and operationally closed at commit `8bc8707a52cabc7403f2376a47635faa269660d4`; Wave 4 Step 1 is complete and the independent Step 2 Track C A4-D and Track B A4-F/A4-J draft rows may start.
20. Wave 4 `A4-D` is accepted and operationally closed at commit `f192a2d0fbdc56289ab8b812df714bfc72ab0883`.
21. Wave 4 `A4-F` and the report-only `A4-J` draft are accepted and operationally closed at commit `6db0be11ff526196b81963fee72f01380e923b59`; later scoped A4-J Track E differential evidence is locally closed at `dc4f8fd57514dd6e48c1d871857812532ffe465f`, pending integration.
22. Treat `docs/design/Formal-Intervention-Gates-Refinery.md` as the approved formal-gate design direction; the former A4-J report-only draft did not satisfy the hard differential-evidence gate. The later Step 7 evidence covers only its reviewed fixtures and does not itself open the Wave 4 gate.
23. Owner decision 2026-08-08 opened the separate Track E `CI15-G` lifecycle; it is accepted and closed under candidate `.github/workflows/runtime-ci.yml#d3ea9da19eac8504d788b3478c6bfbf08714ee1162e86d0860baa5a69227b994`, `GREEN`, exact `ACK_ONLY`, and implementation commit `1f6d036d2d0dd2f214f2190aec166340b14c967b`. `unity-client-ci` and `scenario-replay-ci` remain blocked. This sequencing exception does not reopen CI15-D, alter the Wave 1.5 gate, or join any A4 candidate.
24. Wave 4 `A4-E` is accepted and operationally closed at commit `9a90c4ed6ccebb88c82c02ffb2e66875f59245e9`; its four-finding repair recheck is `GREEN`/`PASS` with exact `ACK_ONLY`, so Step 4 planning may begin.

## First actionable step — post-closeout delivery

```text
P1, P2 and bundled Step 7 A4-I/A4-J are locally closed in the exact order
`435fc126013e4b3c02a0925b4ea23e9bc19efcbc` ->
`59e2a42c0fbf84e9e1b311f299908e964803cf8a` ->
`dc4f8fd57514dd6e48c1d871857812532ffe465f`. Meta reconciles only the
three governance files; the existing orchestrator applies its prescribed delta
and returns it for a second Meta read-only check, then makes the authorized
three-file local governance commit. Verify remote base and complete branch
diff before scoped push, PR, required composition CI, merge commit and exact
`main` target CI. The former Track E INITIAL plan is historically RED; Step 8
remains unopened.
```

Post-closeout delivery boundary:

```text
Preserve the accepted candidate bytes, private solver proof, Core authority,
hidden-truth and formal no-overclaim gates. Local closeout is not remote CI
or `main` integration. The Owner authorized delivery through verified
`terekzoltan/RingFall` `main` integration, not Step 8, Wave 4 closeout or a
new Epic.
```

W1-S1 closeout note, 2026-06-14:
- `src/ringfall-contracts/README.md`, `src/ringfall-contracts/docs/Contract-Versioning.md`, `src/ringfall-contracts/schemas/README.md`, and six schema-group `.gitkeep` files form the accepted C1-A/C1-B baseline.
- Step review verified no `*.schema.json`, schema bodies, examples, validation tools, runtime code, configs, scenarios, Unity files, provider/model behavior, or simulation logic.
- W1-S2/C1-C,C1-D was the next gated planning target after W1-S1 and is now accepted.

W1-S2 closeout note, 2026-06-14:
- `src/ringfall-contracts/schemas/packets/` now contains exactly five W1-S2 schema drafts: `avatar-pulse-packet.schema.json`, `scene-action-packet.schema.json`, `work-order-request.schema.json`, `tool-action-request.schema.json`, and `execution-result.schema.json`.
- Review fixes tightened `SceneActionPacket.actions[]`, `WorkOrderRequest` targeting, `ExecutionResult.hidden_effects`, and observable result objects before commit.
- No examples, validation tooling, runtime code, configs, scenarios, Unity files, provider/model behavior, C1-E schemas, trace schemas, eval schemas, or simulation logic were added.
- W1-S3/C1-E was the next gated planning target after W1-S2 and is now accepted.

W1-S3 closeout note, 2026-06-14:
- `docs/plans/W1-S3-C1-E-Track-C-Packet-Usability-Review.md` records Track C packet-usability findings and Track B/Meta handoff guidance.
- `src/ringfall-contracts/schemas/packets/` now contains exactly eight packet schema drafts, including C1-E `institution-brief.schema.json`, `institution-order.schema.json`, and `council-doctrine-packet.schema.json`.
- Review fixes enforced withholding traceability when `withheld_items_count >= 1` and routed remaining semantic validation debt to future C1-I/C1-J invalid fixtures.
- No examples, validation tooling, runtime code, configs, scenarios, Unity files, provider/model behavior, trace schemas, memory schemas, eval schemas, cost schemas, or simulation logic were added.
- W1-S4/C1-F,C1-G was the next gated planning target after W1-S3 and is now accepted.

W1-S4 closeout note, 2026-06-15:
- `src/ringfall-contracts/schemas/` now contains exactly fourteen schema drafts: eight packet schemas, three trace schemas, one state schema, and two memory schemas.
- Track B added `run-manifest.schema.json`, `cognition-trace.schema.json`, `action-trace.schema.json`, `state-diff.schema.json`, `claim-record.schema.json`, and `memory-update.schema.json`.
- Review fixes aligned `ClaimRecord.claim_type` with the canonical memory taxonomy and routed remaining semantic validation debt to future C1-I/C1-J fixture/tooling work.
- No examples, validation tooling, runtime code, configs, scenarios, Unity files, provider/model behavior, cost schemas, eval schemas, or simulation logic were added.
- W1-S5/C1-H was the next gated planning target after W1-S4 and is now accepted.

W1-S5 closeout note, 2026-06-15:
- `src/ringfall-contracts/schemas/` now contains exactly sixteen schema drafts after adding `traces/cost-event.schema.json` and `eval/eval-summary.schema.json`.
- Track D added CostEvent cost/model/provider evidence fields without runtime provider behavior; Track E added EvalSummary replay/eval summary fields without EvalEvent or eval-runner behavior.
- Review fixes reconciled the shared schema README so both split-lane C1-H schemas are documented together.
- Remaining semantic validation debt for CostEvent, EvalSummary, and source-ref vocabulary checks is routed to future C1-I/C1-J fixture/tooling work.
- No examples, validation tooling, runtime code, configs, scenarios, Unity files, provider/model behavior, eval runner code, runtime cost collection, or simulation logic were added.
- W1-S6/C1-I,C1-J was the next gated planning target after W1-S5 and is now accepted.

Wave 1 planning gate note, 2026-06-14:
- `docs/plans/Ringfall-Wave1-Planning-Brief-v01.md` is the Meta gate for Wave 1 entry.
- Track B W1-S1/C1-A/C1-B is implemented and accepted.
- Track B W1-S2/C1-C,C1-D is implemented and accepted.
- W1-S3/C1-E packet usability review and institution/council schemas are implemented and accepted.
- W1-S4/C1-F,C1-G trace and memory/state schemas are implemented and accepted.
- W1-S5/C1-H cost-event and eval-summary surface review is implemented and accepted.
- W1-S6/C1-I,C1-J valid/invalid examples and schema validation tooling is implemented and accepted; W1-S7/C1-K cross-track contract handoff review is the next gated step.
- Model-policy note before Wave 1 start: Ringfall stays OpenRouter-only; prefer free model lanes where stable, but require `deepseek/deepseek-v4-flash` as the explicit low-cost paid fallback instead of assuming free quota availability.

MetaOps sync closure note, 2026-06-14:
- `RF-STATUS-SYNC-01` closed the stale post-Wave-0 frontier drift across the Combined Plan, Meta Handoff, and local FAL active context.
- `RF-GUARDRAIL-SYNC-01` aligned the Design Canon guardrail summary, Risk Register detailed G1-G10 sections, and automatic hold trigger wording with `docs/ops/Ringfall-Risk-Register-and-Design-Guardrails-v01.md`.
- The guardrail sync touched ignored/private canon policy files only; this Combined Plan note is the tracked handoff record.
- Wave 2 runtime implementation remains blocked until Wave 1.5 contract CI readiness is accepted or Meta explicitly records a CI-debt exception.

---

# 14. Blocked-state fallback guidance

If a track is blocked, use these fallback paths.

## Track A fallback work

Allowed:
- read Unity UX doc,
- sketch artifact loader view model assumptions,
- draft UI panel notes,
- no implementation depending on unstable schemas.

Forbidden:
- inventing truth state,
- live sim UI before artifacts,
- full 3D gameplay work.

## Track B fallback work

Allowed:
- schema examples,
- contract tests,
- deterministic seed utilities,
- state model notes.

Forbidden:
- provider calls,
- Unity truth logic,
- LLM prompt semantics.

## Track C fallback work

Allowed:
- role cards drafts,
- prompt shape notes,
- memory/belief examples,
- L2/L3 stance refinement.

Forbidden:
- production prompt output that does not match schemas,
- hidden truth in actor context,
- expanding actor roster beyond FP1.

## Track D fallback work

Allowed:
- model policy config draft,
- OpenRouter adapter skeleton behind mock,
- cost event shape review.

Forbidden:
- real API dependency in tests,
- silent model changes,
- making brain mutate state.

## Track E fallback work

Allowed:
- eval rubric drafts,
- artifact validation scripts against examples,
- hidden leak test plans,
- review package templates.

Forbidden:
- relying only on LLM judge,
- treating dev cheap as canonical.

---

# 15. What “good progress” means after 2–3 weeks

## Best-case near-term outcome

After an effective early implementation period, Ringfall should have:

- repo skeleton and docs imported,
- schemas and examples validating,
- C# headless core building,
- first deterministic Aster seed run,
- Python brain mock returning a valid packet,
- artifact bundle smoke path,
- early eval hard gates in place.

## Bad false-positive outcome

A bad early outcome looks like:

- nice Unity mockup but no artifacts,
- model calls producing impressive text but no validation,
- vague actor roleplay but no world effects,
- schema drift between tracks,
- no replay/eval evidence,
- FP1 scope expansion.

---

# 16. Meta Coordinator responsibilities for this plan

Meta must:

- maintain source-of-truth order,
- prevent FP1 scope creep,
- sequence track handoffs,
- require artifacts for claims,
- enforce findings-first review,
- enforce formal-gate no-overclaim language and unsupported-surface diagnostics,
- update decision log when locked decisions change,
- stop hidden truth leaks,
- stop direct LLM state mutation,
- keep dev cheap/canonical distinction clear.

Meta should not:

- implement major feature code by default,
- let tracks silently adapt broken contracts,
- reopen model choices casually,
- couple Ringfall to FAL runtime too early.
- treat `Refinery valid` as full-world correctness or as permission to bypass Core validation.

---

# 17. Open design questions intentionally left unresolved

These are not blockers for Wave 0.

- exact public license
- UI Toolkit vs uGUI
- exact first dev active actor count
- exact demo sim-day length
- DTO generation vs hand-written records
- final remote provider
- public export policy
- L3 heavy debate mode
- Charter Auditor soft veto mode
- future model bakeoff timing
- exact Refinery integration route: local Docker CLI, Java library, or a later pinned tool wrapper
- first formal-gate CI activation timing after F1 fixtures and differential harness exist

Do not block Wave 0 or Wave 1 on these.

---

# 18. Initial coordination notes for sequencing kickoff

These notes are for the first Meta Coordinator `WAVE START`.

1. The planning core is complete enough for implementation handoff.
2. The next correct move is Wave 0.
3. Do not start with models, Unity polish, or scenario expansion.
4. The first contract danger is schema drift.
5. The first architecture danger is core/brain boundary erosion.
6. The first product danger is scope creep.
7. The first eval danger is missing artifacts.
8. Track B is the earliest critical path.
9. Track E should start earlier than feels necessary.
10. Track A should wait for artifact shapes before serious UI implementation.

---

# 19. Final summary

Ringfall should now move from planning canon to implementation.

The first implementation objective is not to make the world impressive.  
It is to make the world **structured enough that impressive behavior can become trustworthy**.

The near-term path is:

```text
Wave 0 → Wave 1 → Wave 2 → Wave 3 → Wave 4
repo/docs → contracts → core → brain → Aster vertical + first formal intervention gate
```

If the Aster vertical becomes real, replayable, and formally bounded at the intervention surface, the rest of Ringfall has a foundation.
If the project skips to UI, models, or broad world scope before that, it risks becoming LLM theater.

Implementation motto:

> Build the smallest real Ringfall vertical, not the largest fake Ringfall surface.
