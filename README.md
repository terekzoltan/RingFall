# Ringfall

Ringfall is a replayable, inspectable, LLM-heavy civilization simulation set in a fractured orbital ring. It is built around deterministic simulation boundaries, typed action/tool contracts, memory/belief/truth separation, institutional distortion, council doctrine, OpenRouter-based model orchestration, and a Unity-rendered observer client.

The repository includes the deterministic Aster seed, schema-checked Brain proposals, and bounded, formally gated Core execution. The local host can deliver a completed Core outcome to its issuing actor through the Aster result inbox.

## Try the Aster result inbox

With the .NET 10 SDK and the Python dependencies in `requirements-dev.txt` installed, run the end-to-end example from the repository root:

```sh
dotnet test src/ringfall-core/Ringfall.Core.sln --filter FullyQualifiedName~AsterResultInboxTests
```

The example uses two different Aster actions and Core's publication writer. The first two delivery ticks return separate issuer-visible v0.1 results. Replaying a receipt delivers nothing twice. The fixture runs locally without a provider call.

For published outcomes, run the existing Brain CLI from `src/ringfall-brain`:

```sh
python -m ringfall_brain.cli inbox --actor A1 ID1=MANIFEST_SHA256_1 ID2=MANIFEST_SHA256_2
```

Use the invocation ID and manifest hash recorded by the trusted local gate host in each original publication receipt. The host chooses the actor and supplies the receipt pins independently of candidate input. Keep the host's local temporary directory and receipt channel under its control. The CLI loads only the receipt, manifest, action trace and execution result, and outputs a schema-checked projection containing the issuer's summary, identifiers and execution status. Input conflicts, wrong recipients and altered artifacts are rejected.

One command opens one process-local inbox. Each argument advances its delivery sequence. Duplicate publications produce a null result without consuming another delivery tick inside the Core inbox. Cross-process deduplication and simulation clock advancement are outside this API.

### Run the December Aster DEV trial

From the repository root in an ordinary PowerShell, with .NET 10, Python and the
development dependencies already available, run:

```powershell
$oldTemp, $oldTmp, $oldPythonPath = $env:TEMP, $env:TMP, $env:PYTHONPATH
$trialTemp = Join-Path ([IO.Path]::GetTempPath()) ("ringfall-dec-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $trialTemp -ErrorAction Stop | Out-Null
try {
    $env:TEMP = $env:TMP = $trialTemp
    $env:PYTHONPATH = Join-Path $PWD 'src/ringfall-brain'
    $gateRoot = Join-Path $trialTemp 'opencode'
    if (Test-Path -LiteralPath $gateRoot) { throw 'opencode present before trial' }
    'opencode before: absent'
    dotnet restore src/ringfall-core/Ringfall.Inbox/Ringfall.Inbox.csproj --source $trialTemp -p:NuGetAudit=false
    if ($LASTEXITCODE -ne 0) { throw 'offline restore failed' }
    python -B -m ringfall_brain.cli aster-local-session --requests src/ringfall-brain/examples/aster-local-session.example.json
    if ($LASTEXITCODE -ne 0) { throw 'DEV trial failed' }
    if (Test-Path -LiteralPath $gateRoot) { throw 'opencode present after trial' }
    'opencode after: absent'
} finally {
    $env:TEMP, $env:TMP, $env:PYTHONPATH = $oldTemp, $oldTmp, $oldPythonPath
    Remove-Item -LiteralPath $trialTemp -Recurse
}
```

Only the newly created temporary directory is removed. Python and the .NET host
inherit its process-local `TEMP`/`TMP`. The trusted DEV host loads the Aster
fixture once, then processes the schema-valid requests against that same state.
It binds the real A1/A2/A1 actors and advances its clock once per handled request;
the example's claimed issuer, layer, and tick `99` do not control the session.
The outstanding results are read in reverse processing order to show that reads
do not assign ticks.

| Request packet | Schema validation | Core issuer / processing tick | Core decision / execution status | Issuer-visible result ID |
|---|---|---|---|---|
| `dec-a1-first` | `passed` | A1 / 0 | `allowed` / `success` | `execution-result:dec-a1-first` |
| `dec-a2-denied` | `passed` | A2 / 1 | `denied` / `rejected` | `execution-result:dec-a2-denied` |
| `dec-missing-mode` | `failed` | none | no Core handling (`core: null`) | none |
| `dec-a1-last` | `passed` | A1 / 2 | `allowed` / `success` | `execution-result:dec-a1-last` |

Both A1 dry runs are non-mutating; A2 lacks the grid-panel tool reference. The
JSON is a trusted host report combining the submission audit and separate
issuer-specific reads. In `reads`, expect ticks `2, 1, 0`, `wrong_issuer: null`
and `replay: null` for each packet, and a single `delivery` for the bound issuer.
Each delivery carries its original processing tick and the existing result
projection: packet identifiers and status, contract type/version, and
`issuer_observable.summary`. It contains no hidden-world metrics, state diffs,
or effect references. This is a local DEV trial with no formal proof or
cross-process inbox guarantee.

For the Track D compatibility check, use separate controlled A1 gate receipts
with the shipped `inbox --actor` command above. Send the WorkOrder receipt, the
tool receipt, then the first receipt again. Expect `schema_valid: true`,
delivery ticks `0, 1, 2` with `success`, `deferred`, and `null`, respectively,
and no internal fields. `AsterResultInboxTests` includes this receipt-based smoke
using Core's fixture publication writer; the December trial does not use it.

## First Playable Scope

The first playable target is **Ringfall FP1: Aster/Vireo/Black Seam Slice**.

FP1 is intended to prove that a headless, artifact-driven L1/L2/L3 LLM society simulation can run, act, remember, distort information, escalate decisions, create cascades, and be replayed/evaluated from artifacts.

Initial FP1 scope:

- Aster Industrial / Utility Sector
- Vireo Bio-Life Support Sector
- Morrow Chain mobile habitat / convoy
- Black Seam deepworks branch
- House Cerulean merit-house / academy subsystem
- 50 named L1 embodied LLM avatars
- 21 named L2 institutional LLM seats across 7 embodied institutions
- 7 named L3 council/doctrine LLM seats
- 78 total named LLM actors/seats

Primary FP1 demos are Aster Heat Alarm, Vireo Symptom Cluster, Black Seam Protocol Access, Morrow Chain Manifest Fracture, and House Cerulean Patronage Pressure.

## Architecture Stance

Ringfall is headless-first and artifact-first. The authoritative simulation must run without UI, produce inspectable artifacts, and support replay/eval before any visual layer becomes mandatory.

Ringfall also adopts a bounded formal intervention gate direction for future execution-impacting LLM proposals. The approved approach is not a full formal world model: Refinery, if introduced, must model only a named intervention family such as Aster L1 tool/work-order proposals, memory/visibility updates, institution orders, or council doctrine decisions. Unsupported surfaces must be diagnosed as unsupported rather than treated as valid. See `docs/design/Formal-Intervention-Gates-Refinery.md`.

Core boundaries:

- **Core:** C#/.NET deterministic simulation core and headless runner own authoritative world truth, validation, state transitions, event logs, state diffs, and snapshots.
- **Brain:** Python LLM orchestration service/CLI owns prompts, OpenRouter calls, model policy, strict packet generation, retries/fallbacks, cost events, cognition traces, and memory retrieval context.
- **Contracts:** JSON Schema is the canonical cross-language contract surface, with C#/Python bindings or DTOs added later.
- **Client:** Unity 6.3 LTS 3D-rendered 2.5D observer visualizes runs, replays, inspectors, timelines, and overlays, but does not own truth.
- **Batch/replay/eval:** scenario runners and tooling consume artifacts as evidence.
- **Formal intervention gates:** future Refinery models may check bounded candidate facts between JSON Schema validation and Core authority validation; they never own truth and never directly mutate runtime state.

Architectural guardrails:

- LLM minds, deterministic hands.
- Core is authoritative.
- Brain never directly mutates world state.
- Contracts are canonical.
- Formal gates are bounded by intervention family; no full-world formal validation claim is allowed.
- Unity observes; it does not own truth.
- Artifacts are evidence.
- OpenRouter-only for V1/V2 model execution.
- Model policy is free-first where reliable, with `deepseek/deepseek-v4-flash` as the required low-cost paid fallback.
- FAL compatibility is artifact-level first, not a runtime dependency.

## Repository Layout

| Path | Purpose |
|---|---|
| `docs/` | Public-safe placeholders; private canon is ignored until export review. |
| `src/` | Source code, including the Wave 1 contract layout/schema drafts, Wave 2 C# deterministic core/headless runner, and Wave 3 Python brain skeleton. |
| `client/` | Future client code. Empty in this skeleton. |
| `configs/` | Example configs only; no local secrets. |
| `scenarios/` | Future scenario packs. Empty in this skeleton. |
| `data/` | Local/generated run artifacts; ignored except `.gitkeep`. |
| `tests/` | Future tests. Empty in this skeleton. |
| `tools/` | Developer utilities, including the Wave 1 contract schema checker and Wave 2 core artifact smoke validator. |
| `infra/` | Optional deployment/remote-run material later. Empty in this skeleton. |

## Current Non-Goals

- no production runtime schema service or generated contract bindings; current validation tooling is developer-only
- no full formal world model
- no Unity project yet
- no OpenRouter/model execution yet
- no real provider credentials or local secrets
- no FAL runtime dependency
- no public release quality claim
- no private design canon in public history

## Source Of Truth

The detailed source-of-truth documents are private/local for now and are excluded by `.gitignore`, except for explicitly committed public-safe planning material. Public documentation should be added only after a deliberate sanitization/export review.

## Privacy And Local State

- `.fal/` is local/private FAL coordination state and is ignored.
- `.opencode/`, `.swarm/`, and `kontext/` are local tool/session state and are ignored.
- `data/runs/`, traces, replays, eval outputs, local configs, and secrets are ignored by default.
- `ringfall-canonical-docs-clean.zip` is a local source archive; live canon is markdown under `docs/`.
- `docs/**/*Ringfall-*.md` and the private Combined plan are ignored until public export review.
