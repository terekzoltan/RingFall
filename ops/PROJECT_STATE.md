# RingFall Project State

Updated on 2026-12-08 for the December Aster trial placement review.

## Active frontier

The PR001-A result inbox shipped on 2026-12-05 in [PR #8](https://github.com/terekzoltan/RingFall/pull/8).
The integrated main commit is `490adec3d9050d20ae5d28204387597c1a816de2`.
[Core/Brain CI](https://github.com/terekzoltan/RingFall/actions/runs/47548072995)
and [Contract CI](https://github.com/terekzoltan/RingFall/actions/runs/47548073048) passed for that commit.

The trusted local host can deliver distinct issuer-visible results across two delivery advances.
The inbox suppresses duplicate deliveries within its lifetime.
The Python client and local host use the example in the [README](../README.md).

## December milestone

On 2026-12-08 the Owner selected [RF-DEC-E01, the Aster local CLI/Python trial](../docs/plans/Combined-Execution-Sequencing-Plan.md#rf-dec-e01).
The dedicated branch `codex/dec-multi-actor` starts at integrated main
`9d7c835bdc625193ad8c403cee38ae214a3b1baf`. The PR #8 inbox above is
the consumer baseline.

**READY — placement only.** Independent Meta approved the exact three-file proposal in
`op-32e6afb2-9b6d-405b-829d-e4e92b84ad5c` (result SHA-256
`5da0ff3c0c11b7c8b0c385cfe612550ccf143a1ffaddc851c3f2b68c198d1012`).
The `ringfall-dec-multi-actor` binding to `codex/dec-multi-actor` and the distinct
enrolled `ringfall-a4g` Track B participant were verified on 2026-12-08.
Track B runs the two-issuer, three-Core-tick DEV trial, Track D checks
CLI compatibility read-only and independent Meta records its first verdict on
the exact candidate. Wave 4 Step 8 and external model trials remain unopened.

## Retired work

The earlier arena approach and the Collector VM/ISO/Build route are retired.
Restore04 succeeded. The Collector Build had zero launches at the stop.
The offline driver did not run. Earlier evidence retains its recorded scope.
The Owner's retirement decision closes this direction without replay.

The [Combined plan](../docs/plans/Combined-Execution-Sequencing-Plan.md) retains the acceptance boundaries.
The [prior main State](https://github.com/terekzoltan/RingFall/blob/490adec3d9050d20ae5d28204387597c1a816de2/ops/PROJECT_STATE.md) preserves the earlier main baseline.

<!-- FAL-OBSERVED-PROGRESS:BEGIN -->
Observed progress awaiting explicit operator enrollment/refresh. No new authority.
<!-- FAL-OBSERVED-PROGRESS:END -->
