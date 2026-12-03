# Checkout and worktree lifecycle: stale siblings and a reconciliation playbook

**Recorded:** 2026-12-03
**Label:** Pilot observation
**Evidence type:** Cleanup of one workspace's accumulated worktrees, branches
and dirty checkouts, with the pre-convergence proofs recorded.
**Status:** One workspace using git worktrees with sibling dependency
symlinks; the playbook is what was actually run, not a proposed standard.
**Limitations:** The untracked-identity check relied on every untracked file
being byte-identical to an upstream file; genuinely divergent untracked work
would have stopped the playbook at step 2 (fail closed). The backups live in
`/tmp` and are ephemeral. Nothing here proves other homes need the same
discipline.
**Reproduce:** in each repo,
`git merge-base --is-ancestor HEAD origin/main` proves no local commits can be
lost; `git show origin/main:$f | cmp -s - $f` per untracked file proves the
file is a duplicate of upstream; then `git reset --hard origin/main` and
`git status --porcelain | wc -l` prints 0. Pre-cleanup counts: 31 worktrees
across five repos (`git worktree list`), 9 residual local branches from merged
PRs, 5 dirty main checkouts.

## Question

Does the pattern's worktree-per-task habit need a matching teardown and
reconciliation discipline, and what fail-closed checks make converging a dirty
checkout safe?

## Observation

A multi-repo session accumulated 31 merged or stale worktrees, 9 residual
local branches from merged PRs, and five main checkouts carrying stale copies
of files that merged PRs had since superseded. Convergence was safe only
because two proofs ran first: every checkout HEAD was an ancestor of
`origin/main` (no unpushed work), and every untracked file was byte-identical
to a file already upstream (duplicates, not unique work). Only then were the
checkouts reset; all five ended clean at their merged-PR tips with zero dirty
entries.

The sharpest failure was a stale sibling: `.worktrees/nicegui-ai` symlinked to
a main checkout still at its pre-Coolicons tip, so local gate runs in the
consumer repo failed with phantom import errors (`mth.icons` not found), and
the independent reviewer for `magitech-ui#9` initially read the staleness as a
real defect before self-diagnosing it against `origin/main`. The symlinks
self-healed only because the underlying checkouts were converged afterwards.

## Proposal recorded (hypothesis)

Teardown belongs in the loop: once a PR merges, remove its worktree, delete
the local and remote branch, and verify none remain — the same evidence
discipline as the rest of the loop. A reconciliation step should run the two
proofs above before any reset, and a freshness check on sibling symlink
targets would have surfaced the stale-sibling hazard before a reviewer spent a
run diagnosing it.
