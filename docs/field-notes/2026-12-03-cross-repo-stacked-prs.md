# Cross-repo stacked PRs: merge-ref signature and type ripple

**Recorded:** 2026-12-03
**Label:** Pilot observation
**Evidence type:** Required-check and merge-state output from one stacked
cross-repo PR pair, plus one consumer-gate failure following a shared-library
type change.
**Status:** Two repos, one workspace, GitHub Actions and GitHub merge state;
the signatures are GitHub-specific and are not generalised to other forges.
**Limitations:** One observed instance of each signature. The hypotheses below
have not been tested on another forge, another stack, or a second session.
**Reproduce:** on the pre-rebase `magitech-ui#9` branch,
`gh pr checks 9 --repo magitech-ai/magitech-ui` reported "no checks reported on
the ... branch" while `gh pr view 9 --json mergeStateStatus` returned `DIRTY`;
after the dependency PR merged and the branch rebased, the same commands showed
`test` pending then pass (75 tests, 100% coverage).

## Question

What does a cross-repo stacked PR look like in CI, and what gate ripple follows
from merging a shared-library type change?

## Observation

`magitech-ui#9` imported `nicegui_ai.mth.icons`, which existed only in the
then-unmerged `nicegui-ai#7`. GitHub could not build the merge ref, so the
required `test` check never started and the UI reported "no checks reported on
the branch" with `mergeStateStatus: DIRTY` — a state that reads like a broken
branch but is actually an unmergeable dependency. After #7 merged and #9
rebased onto `main`, the same PR ran green with no code change on the failing
surface.

Separately, `nicegui-ai#5` had changed `MthState.available_models` to
`list[MthModelOption]`; `magitech-ui`'s required mypy then failed on the
unrelated stacked PR (`SettingsModal` still typed `list[str] | None`). The
consumer repo's gates had not been run when the shared-library change merged,
so the breakage surfaced only later, through an unrelated PR. The fix `main`
subsequently merged for it (#8) also aligned the types differently — id-keyed
model selection — which the first in-branch fix would have silently regressed.

## Hypotheses for further testing

A cross-repo stacked PR has a distinct CI signature ("no checks reported" plus
a DIRTY merge state) that tooling could report as *waiting-on-dependency*
instead of *broken*. And a cross-repo work phase should run consumer-repo gates
immediately after merging shared-library type changes, rather than discovering
the ripple through the next unrelated PR.
