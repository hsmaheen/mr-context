# Intent

> A description of the problem being solved, the desired observable behavior, and the boundaries within which that behavior must hold, independent of how it is implemented.

Two implementations with different architectures should pass the same review if they meet those obligations. Keep a technical choice here only when it is itself binding, such as a contractual protocol. A latency budget can be binding. Adding an index usually belongs in implementation planning.

[Read the full story in What the Diff Doesn't Tell You](../blog/what-the-diff-doesnt-tell-you/article.md)

A working spec may include sketches, file names, tasks and dead ends. Extract the agreement before coding. A reviewer needs enough detail to tell a plausible solution from a correct one. A spec can then finish its job without becoming another document engineers must maintain.

## How to read version 1

[Full example](../examples/intent.yaml) · [Scope change](../examples/decisions.yaml)

| YAML field | Meaning |
| --- | --- |
| schema_version, change, revision, status | Format version, shared change key, positive intent revision and draft or confirmed state. A schema change differs from a product decision. |
| sources, purpose | References to accessible inputs and the outcome for the user. Suppressing every report protects scores but leaves managers without feedback. |
| scope | Actors, responsibility of this MR, dependencies and follow-up work. Review aggregate reporting without demanding a later dashboard redesign. |
| requirements | Individually addressable behaviors, including refusals and failure states. |
| invariants | Properties that hold across groups, roles and request order. |
| acceptance | Given/when/then examples with covers links to rules. |
| constraints | Existing behavior to preserve, compatibility, accessibility, privacy or measurable limits where required. |
| non_goals | Explicit exclusions. A deferred capability does not prohibit all related code. |
| open_questions | Missing information that could affect review. Never silently promote a guess. |

## Why examples alone can mislead

“Suppress any report with fewer than five respondents” is concrete and easy to test. A manager can still compare six responses averaging 7.5 with a known subset of five averaging 8. The difference in totals gives the sixth score, 45 − 40 = 5. Both reports meet the threshold. Neither returns a row for an individual.

SURVEY-42 distinguishes direct disclosure (INV-01) from unique reconstruction using permitted reports and known rosters (INV-02). The product owner explicitly added the latter in DEC-01. It does not logically follow from a five-person minimum. A necessary implication of INV-02 is that reversing the order of these two requests cannot make the disclosure acceptable.

Apply the rule to every reporting role. Preserve useful exact aggregates where safe. Withholding everything would miss the purpose. A predefined catalog is one candidate implementation, never proof of anonymity. Even a single exact mean at the maximum possible score can reveal every response. This fictional scope covers one closed survey, known membership and scores the viewer can deduce with certainty. It makes no general claim about privacy against arbitrary outside information.

## Extraction rules

1. Use approved sources and subsequent authorized clarifications. Flag conflicting sources with their consequences. Recency alone cannot confer authority.
2. Label directly supported rules explicit. A derived rule must point to its premise and hold for every valid solution. Put uncertain cases in open_questions.
3. Preserve stable IDs across revisions. Keep the previous agreement available and link each substantive change to its decision. A proposal leaves the confirmed version intact.
4. Present a short preview for human confirmation. If the diff is the only input, label the reconstruction draft and disclose the missing source. It cannot independently demonstrate what was omitted.
5. Keep only material fields. In v1 include the header, sources, purpose, this MR’s scope and at least one reviewable rule. Omit irrelevant lists. For a refactor the main rule might be preserving an existing API.

**Quality check** — Can another engineer explain who benefits, what should change, what must remain true and how to recognize failure without reading a proposed solution?
