# RingFall Project State

Updated on 2026-12-07 for the PR001-A inbox delivery.

## Active frontier

The PR001-A result inbox shipped on 2026-12-05 in [PR #8](https://github.com/terekzoltan/RingFall/pull/8).
The integrated main commit is `490adec3d9050d20ae5d28204387597c1a816de2`.
[Core/Brain CI](https://github.com/terekzoltan/RingFall/actions/runs/47548072995)
and [Contract CI](https://github.com/terekzoltan/RingFall/actions/runs/47548073048) passed for that commit.

The trusted local host can deliver distinct issuer-visible results across two ticks.
The inbox suppresses duplicate deliveries within its lifetime.
The Python client and local host use the example in the [README](../README.md).

## Next product decision

The proposed next slice extends the local example to multiple actors and ticks,
checks that the CLI reports the actual schema-validation result, and removes
the dependency on an operator-specific temporary directory.
It requires a separate Owner prioritization decision.
Wave 4 Step 8 and external model trials remain unopened.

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
