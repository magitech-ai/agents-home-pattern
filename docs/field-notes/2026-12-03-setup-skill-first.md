# Setup Skill Must Run First in a Connected Repo

**Recorded:** 2026-12-03
**Label:** Hypothesis
**Evidence type:** Pilot observation plus one workspace decision
**Status:** Recorded as workspace law (agents-home D-034); awaiting broader testing
**Limitations:** One workspace, one incident; the enforcement mechanism is
prose law, not a CI gate, so compliance is currently voluntary.

**Claim (hypothesis):** in an agent home pattern setup, running the per-repo
setup skill — the one that scaffolds the issue tracker record, triage label
vocabulary, and domain-doc layout (`GLOSSARY.md`, `docs/adr/`) — is the first
thing that must happen in the agents home and in every repository connected to
it, before the other engineering skills are used.

**Basis (pilot observation):** the Magitech workspace's `agents-home` ran for
its whole life without its setup skill being executed. The gap surfaced on
2026-12-03 when a Jev CLI decision session needed to record a glossary and a
decision entry and found no `GLOSSARY.md` and no `docs/adr/` scaffold — the
domain-doc layout the engineering skills assume had simply never been created.
The user confirmed they had never run the setup skill in `agents-home` and
asked that running it be made a hard ordering requirement. The workspace
recorded it as law in `agents-home/AGENTS.md` and as decision D-034 in
`agents-home/docs/DECISIONS.md`. The same day the skill was made
agent-invocable (its `disable-model-invocation` flag removed), so the
requirement is self-executing: agents run the skill during onboarding and its
confirm-before-write steps keep the user in control.

**Why a hypothesis, not a standard:** one workspace, one incident. The claim
that "skills fail noisily enough to force the setup ritual" is untested in
fresh onboarding of other repositories and harnesses; the repo-map drift gate
(2026-11-23) is the closest prior art for an enforced ordering rule.

**Reproduce:** `ls /mnt/storage/projects/magitech/agents-home/GLOSSARY.md`
fails before 2026-12-03 and succeeds after; the decision text is
`docs/DECISIONS.md` § D-034 in
[`magitech-ai/agents-home`](https://github.com/magitech-ai/agents-home), and
the gap report is the soul-space note
`skills/soul-space/notes/2026-12-03-askjev-and-setup-skill.md` in the same
repository.
