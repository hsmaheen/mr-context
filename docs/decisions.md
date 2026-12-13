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

## Three moments in PAY-42

1. **Scope changes.** The product owner narrows series cancellation to one occurrence. DEC-01 records the old agreement and why it changed. Revision 2 adds the rule preserving future payments. The reviewer can distinguish deliberate removal from accidental omission.
2. **Implementation changes.** DEC-03 replaces DEC-02. Reusing a version check avoids another service but might require retries. INV-02 stays unchanged. Check whether the background worker actually participates.
3. **Uncertainty remains.** DEC-04 asks about repeat calls. Ask for a decision if the answer affects correctness. A missing message preference alone cannot support a defect report.

Keep the active summary short and preserve superseded entries in history. During review amend the same record. After merge, decisions usually stay with the change. Promote a lasting cross-system policy to an architecture decision record only when future work needs to follow it.
