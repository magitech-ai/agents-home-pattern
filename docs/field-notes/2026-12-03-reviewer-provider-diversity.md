# Reviewer-provider diversity as a merge-gate condition

**Recorded:** 2026-12-03
**Label:** Open question
**Evidence type:** Provider availability during one four-PR merge session,
recorded as a question for the open-questions list.
**Status:** Open question; no pilot has tested any diversity threshold.
**Limitations:** Availability was observed once, in one session, on one
provider setup; it says nothing about the long-run availability of any
provider. This note records a question, not a result.
**Reproduce:** not mechanically reproducible — provider quota and enablement
state is time-of-session data. The merges themselves reproduce per the
[agent merge authority](2026-12-03-agent-merge-authority.md) note.

## Question

During the session, two of three alternate reviewer providers were unavailable
(quota exhausted / disabled), so the "different model" independence of the
agent-merge gate rested on a single reachable provider. Under decision D-031's
letter the merges were legitimate; under a stricter reading, independence
degraded from "different model" toward "different label".

How many independent reviewer providers does the compensating control require?
Should the gate fail closed below a threshold (fewer than N reachable
independent providers), and should reviewer-provider diversity be a tracked
conformance claim rather than an ambient assumption?

## Related data point

Nine delegate review runs covered the four PRs, including one correct
self-remediation of a false positive (a reviewer diagnosed phantom import
errors as stale-sibling staleness rather than a real defect) and one
pre-existing-drift catch correctly treated as a merge blocker. Detection
quality held up even with one provider; the open question is about
independence, not competence.
