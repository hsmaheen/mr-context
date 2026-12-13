# Decision log

> A selective record of consequential decisions made during the development of a change, capturing the context in which they arose, the rationale behind them, and the implications they carry for the resulting implementation.

It captures stated rationale and outcomes. Exclude raw transcripts, private reasoning, credentials, routine edits and failed attempts with no lasting consequence.

[Read the full story in What the Diff Doesn't Tell You](../blog/what-the-diff-doesnt-tell-you/article.md)

**Selection test** — Would a new reviewer reasonably propose a rejected alternative, misunderstand a trade-off or miss a dependency without this entry?

## Version 1

In [decisions.yaml](../examples/decisions.yaml), schema_version identifies the format. The change key matches [intent.yaml](../examples/intent.yaml) and intent_revision identifies the exact agreement being discussed. Each entry has a stable id, kind, status, authority and a decision or question.

| Record | Include when relevant |
| --- | --- |
| Context | Trigger, source reference, affected rule IDs and previous agreement |
| Resolution | Selected approach, stated rationale and alternatives actually considered |
| Consequence | Accepted cost, assumption, limitation, deferred work or follow-up owner |
| Authority | Who decided, including an agent acting within delegated scope. Never infer human acceptance from silence. |
| Status | proposed, accepted, rejected, superseded or open. Link a replaced decision with superseded_by. |

An open question has no invented rationale. An assumption remains challengeable even inside an accepted decision. Keep IDs stable and avoid recycling them. If a retired rule was removed, reference its earlier revision explicitly in the history.

## Three moments in SURVEY-42

1. **Scope changes.** The product owner clarifies that anonymity must survive comparisons. DEC-01 adds INV-02 and AC-02 to revision 2. The original five-person threshold remains in force.
2. **Implementation changes.** DEC-03 replaces unrestricted filters with predefined groups. A smaller catalog is easier to inspect but limits exploration. Adding noise was considered and conflicts with exact reporting. Verify the assumption that the groups are safe together.
3. **Uncertainty remains.** DEC-04 asks what a manager sees when a report is withheld. The wording is open. The obligation to protect responses still applies, including to any clues in the explanation.

Keep the active summary short and preserve superseded entries in history. During review amend the same record. After merge, decisions usually stay with the change. Promote a lasting cross-system policy to an architecture decision record only when future work needs to follow it.
