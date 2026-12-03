# Agent merge authority under an independent-review gate

**Recorded:** 2026-12-03
**Label:** Pilot observation
**Evidence type:** Four production merges executed by the authoring agent under
the recorded gate, with reviewer verdicts and merge commits as artifacts.
**Status:** One workspace, one harness, one session. The gate described is
decision D-031 in `agents-home`, not a requirement for other homes or
harnesses.
**Limitations:** The reviewer pool degraded to a single reachable provider
model during the session (see the
[provider-diversity](2026-12-03-reviewer-provider-diversity.md) note). "No
post-merge regression" means none observed within the session's verification
window (converged mains, green CI), not a longitudinal claim. Stage C
auto-merge on checks alone remains blocked. The reviewer verdicts live in the
session's delegate-thread record, not as GitHub reviews on the four PRs; on
GitHub only the merges and the rework commits between review rounds are
visible.
**Reproduce:** `gh pr view 7 --repo magitech-ai/nicegui-ai --json state,mergeCommit`
returns MERGED with `main` at `a6f89e2`; likewise `145` in
`magitech-ai/agents-home` (`4f1bbf6`), `108` in `magitech-ai/mth-components`
(`949e276`), and `9` in `magitech-ai/magitech-ui` (`5fdfb5f`). The decision
record is `../agents-home/knowledge/decision-record/decisions/d-031-agent-merge-authority.md`
(skipped by the hermetic link check).

## Question

The Stage A/B pilots established that an independent different-model reviewer
detects real defects. Could that reviewer also serve as the compensating
control that lets the authoring agent perform the merge itself?

## Observation

The human merge gate was lifted deliberately (decision D-031, recorded via
agents-home PR #145) with five conditions: all required checks green (CI as
the authority); an independent different-model review with no unresolved
findings; branch protection satisfied without bypass or override; the head
SHA re-read at merge time; and the change meeting Magitech standards (scoped
diff, local gates run, no unrelated work, no secrets, truthful PR body) — with
fail-closed on any uncertainty. Four PRs were merged agent-side in one session
(the first, nicegui-ai#7, landed three minutes before the decision PR itself;
the user's mid-session authorization preceded all four merges):

| PR | Review outcome | `main` after merge |
| --- | --- | --- |
| nicegui-ai#7 (Coolicons mapper) | APPROVE, first round | `a6f89e2` |
| agents-home#145 (D-031 itself) | REQUEST_CHANGES ×2, then APPROVE | `4f1bbf6` |
| mth-components#108 (plugin-manager rewrite) | REQUEST_CHANGES (storefront docs still advertised the two providers the PR deletes), then APPROVE | `949e276` |
| magitech-ui#9 (Coolicons page hook) | REQUEST_CHANGES ×2 (pre-existing mypy drift; then a redundant, conflicting fix), then APPROVE | `5fdfb5f` |

The reviewer returned REQUEST_CHANGES on three of the four PRs. Two blocks
caught genuine product defects: #108's README and PARITY page still advertised
provider components the same PR deletes, and #9 carried a redundant
settings-modal fix that conflicted with a better fix already on `main` and
would have regressed id-keyed model selection. The third blocked the D-031
rule text itself (#145): stale normative wording and a markdown table row
wrapped across two physical lines. Nine delegate review runs covered the four
PRs (three each on #145 and #9, two on #108, one on #7). Every merge passed
the exact head SHA of the reviewed commit; merges were held while
`mergeStateStatus` was DIRTY or required checks were pending. No post-merge
regression was observed.

## Hypothesis for further testing

An independent different-model review combined with the deterministic gates is
sufficient compensation for agent self-merge in this workspace. More sessions
and other harnesses are needed before treating this as a pattern property
rather than a workspace decision.
