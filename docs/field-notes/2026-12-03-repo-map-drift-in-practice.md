# Repo-map drift in practice: an unmapped high-activity repo

**Recorded:** 2026-12-03
**Label:** Pilot observation
**Evidence type:** Direct inspection of the canonical map and of the session
status output it drives, during a session whose main work happened in the
unmapped repo.
**Status:** One workspace's map. This note extends the tiered drift-gate
pilot; it does not change the gate or its read-only contract.
**Limitations:** "High-activity" is a session-local judgement. The observation
shows the informational tier went unacted-upon in one case, not that a stricter
tier would catch unmapped repos in general.
**Reproduce:** `python3 scripts/session_status.py` in `agents-home` prints no
`magitech-ui` row; `sed -n '/## Other Repos/,$p' AGENTS.md | grep -c "magitech-ui"`
prints 0 — the name does appear elsewhere in `AGENTS.md` (the
no-lowering-the-gate law cites `magitech-ui`'s `_account_action` probe), so the
grep must be scoped to the map section; the pointer bullet `nicegui-ai test
factories` is parsed as a repository and renders as a `test_antigravity.py
MISSING` row.

## Question

C10 recorded repo-map membership drift as informational. Does that tier hold
up when the unmapped repo is the busiest one in the workspace?

## Observation

`magitech-ui` had three PRs merged on the session's date (#6 a brand-header
docs change, #8 the DSH web-interaction parity PR — live model catalog in
Settings, #9 the Coolicons page hook), yet has no entry
in the canonical `## Other Repos` section of `agents-home/AGENTS.md`, so
`session_status.py` — which derives its repo list from that section — silently
omitted it for the entire session. Separately, a navigation *pointer* bullet in
the same map (`nicegui-ai test factories`) is parsed as if it were a repository
and renders as a `test_antigravity.py MISSING` row, costing every reader a
double-take.

The tiered drift gate (D-026) keeps membership informational on purpose: a
checkout may be absent, private, or deliberately unmapped. This session is the
counterweight: sustained real work in an unmapped repo, unflagged. The two
failures are independent — an unmapped active repo, and a pointer that parses
as a repo.

## Fix candidates (hypothesis)

The drift report could flag organisation repos with recent merged PRs that are
absent from the map; and the map format could give pointer bullets a distinct
syntax (a `pointer:` prefix or a table) the parser can skip. Both stay
read-only and leave membership a human decision, preserving C2.
