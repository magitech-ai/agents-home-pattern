# Open Questions

This list tracks questions to answer with pilot evidence, not requirements for
a future protocol.

## Scope and ownership

- Is the pattern primarily personal, team-shared, or useful in both cases?
- What should be canonical in an agent home repository, and what should
  remain local to each code repository?
- How should a curated repo map stay accurate as repositories are added,
  transferred, renamed, unpublished, or present only as local checkouts?
  Should it describe the workspace, the organization, or an explicitly
  selected subset? Candidate approaches include a human maintenance
  checklist, a read-only drift report, or a generated inventory with curated
  annotations; what evidence would justify choosing among them?
- Should one repository hold both human-facing home guidance and machine
  discovery adapters, or should those concerns be split?
- How should a private canonical repository serve collaborators or machines
  that cannot access it?

## Discovery and distribution

- Which harnesses discover the same locations, and which require adapters?
- Should adapters be symlinks, copies, generated files, native configuration,
  or a mix? How should Windows, containers, remote workspaces, and managed
  machines be handled?
- How should installation handle collisions, updates, removals, stale links,
  and a moved canonical checkout? Related, from the
  [checkout-lifecycle note](field-notes/2026-12-03-checkout-worktree-lifecycle.md):
  how stale may a symlinked checkout *target* run before consumer gates break,
  and should a freshness check on sibling links be part of the loop?
- What are each harness's reload, precedence, duplicate-name, and
  project-versus-user-scope rules?
- Is a directory named `home` materially different from `.agents` or another
  name, beyond navigation and harness-specific discovery?

## Interoperability and maturity

- What can be delegated to existing standards such as Agent Skills,
  `AGENTS.md`, and MCP, and what—if anything—remains a distinct contract?
- What repeated independent implementations would demonstrate that this is a
  protocol-worthy pattern rather than a useful convention?
- What testable conformance claims could be made without implying that one
  harness's discovery behavior is universal?
- Which user experiences should count as validation, and how should version
  changes in harnesses be tracked?
- **Passive reminders vs. scheduled automations:** where is the clean boundary
  between (1) passive session-start reminders in `agents-home/reminders.toml`,
  (2) passive recurring nudges, and (3) host-scheduled unattended automations
  (Antigravity automations, `.agents` repeat tasks, OS cron, GitHub Actions
  `on: schedule`)? Tier (1) is trivially portable across harnesses as plain data,
  whereas tier (3) depends on each host's trigger runtime, sandboxing, and kill
  switch.

## Reviewer and merge authority

- How many independent reviewer providers must be reachable before an
  agent-merge gate's "different model" guarantee is meaningful, and should the
  gate fail closed below that threshold? See the
  [reviewer-provider diversity](field-notes/2026-12-03-reviewer-provider-diversity.md)
  note and the agent-merge-authority decision below.

## Decisions

The following choices are recorded as revisable decisions with explicit reopen
conditions in `agents-home/docs/DECISIONS.md`, not permanent doctrine. That
file lives in the private `magitech-ai/agents-home` repository and is not
publicly accessible; the summaries below are the public record:

- **Agent merge authority (D-031):** an agent may merge its own PR once all
  required checks are green, an independent different-model review has no
  unresolved findings, branch protection is satisfied without bypass or
  override, the head SHA is re-verified at merge time, and the change meets
  Magitech standards (scoped diff, local gates run, no unrelated work, no
  secrets, truthful PR body); the gate fails closed on any uncertainty, and
  Stage C auto-merge on checks alone stays blocked.

- **Review artifacts (D-032):** an independent review that a merge decision
  relies on must leave a checkable artifact on the PR itself - verdict,
  reviewer model family, and the exact reviewed head SHA; a verdict recorded
  only in a session thread does not satisfy the merge gate. Complements
  D-031 and extends D-014's durable-audit principle to ad-hoc reviews.
  Reopen when every PR-bearing repo runs a required `Agent review` check,
  which then records verdicts itself.

- **GitHub Discussions scope (D-003):** Discussions are scoped to
  `agents-home-pattern`, not enabled org-wide or on product repos by default.
  GitHub describes Discussions as open-form, often without a clear owner, and
  often not resulting in an actionable task, whereas product repos rely on the
  deterministic `ready-for-agent` issue queue. Revisit when opening public
  repos that need an external community or when cross-repo public dialogue
  emerges.
- **GitHub Projects / roadmap (D-004):** No GitHub Projects board is added yet
  because no roadmap exists and no autonomous issue→PR loop produces work to
  visualize (adding a board now would duplicate state). Revisit when a single
  issue→PR loop produces frequent real work and cross-repo visibility becomes
  a pain point.
