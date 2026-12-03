# Shared Docs Skill Keeps Connected Repos Verified

**Recorded:** 2026-12-03
**Evidence type:** Pilot observation across three repos; generalization is a hypothesis
**Label:** Hypothesis
**Status:** Proposed. Not a pattern requirement; no decision record exists for it.
**Limitations:** one workspace, three Python repos of the same stack, one
harness. The skill's gates cover Python/`uv`/`src/`+MkDocs; other stacks in the
repo map (Godot, voice_io, etc.) were not piloted. There is no deterministic
conformance probe yet, so compliance would currently be voluntary.

**Claim (hypothesis):** in an agent home pattern setup, connected repos should
keep documentation that is *verified against code reality*, and using one
canonical shared skill to create and maintain it beats per-repo bespoke setups.
Whether every connected repo must publish a GitHub Pages site is a separate
question — the valuable part is the verification gates, not the deployment.

**Basis (pilot observation):** on 2026-12-03 the three Pymordial repos were
audited against their source using `inspect.signature` inventories, executed
examples, and `mkdocs build --strict`. Each had drifted differently:

- Pymordial's strict build had four griffe warnings, and a later nav edit
  reverted its canonical URLs from a stale-branch write.
- PymordialBlue's docs build crashed outright (mkdocstrings 1.0.2 against
  pymdown-extensions 13) while its non-strict deploy workflow silently
  published nothing; three documented class names did not exist; the user
  config override resolved against the installed package so wheel installs
  never loaded it.
- PymordialDroid had no docs site at all, a broken README sample calling
  methods that do not exist, and an undocumented 13-subcommand CLI.

The same small gate set — strict build, link audit, symbol-existence checks,
config-vs-YAML comparison, and *executing every example* — caught all of it.
Running the examples caught three API mismatches before they landed. The gates
were consolidated into a `docs-site` skill in `agents-home`, then re-run
against the three repos; that validation itself found three more real defects
(a reverted canonical URL, a wrong `site_url`, and a stale script path in the
draft skill). Jev decisions were validated live against hand-triaged findings
(`choice` matched exactly; a 4-level `score` straddled two levels and was
rejected in favour of a binary gate).

**Counter-evidence / open question:** the sites drifted again *after* the
initial fixes, which argues for continuous enforcement rather than a
one-time "has a docs site" check. A blanket mandate would also hit archived
and incubating repos and stacks the skill does not cover. If this is ever
adopted as a rule it needs a deterministic probe (like D-037's
`check_env_ignored.py`) and an explicit exemption list, plus a named owner for
the skill — the mkdocstrings/pymdown incompatibility will recur on the next
lockfile regeneration.

**Reproduce:** the audits are GitHub Discussions
[`magitech-ai/Pymordial#77`](https://github.com/magitech-ai/Pymordial/discussions/77),
[`PymordialDroid#30`](https://github.com/magitech-ai/PymordialDroid/discussions/30),
[`PymordialBlue#52`](https://github.com/magitech-ai/PymordialBlue/discussions/52);
the skill is `skills/docs-site/` in
[`magitech-ai/agents-home`](https://github.com/magitech-ai/agents-home) with
its validated Jev questions in `references/jev.md`. Re-run
`mkdocs build --strict`, the link audit at
`~/.agents/skills/document-codebase/scripts/verify_doc_links.py --root-dir .`,
and every `examples/*.py` in each repo. Source issue:
[`agents-home-pattern#42`](https://github.com/magitech-ai/agents-home-pattern/issues/42).
