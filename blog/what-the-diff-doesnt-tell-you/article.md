# What the Diff Doesn't Tell You

*Preserving intent and engineering decisions in agent-driven software development.*

## A perfectly reasonable cancellation

In March, a customer asks to skip April’s payment. In April, the payment doesn’t run. The first sign that anything went wrong arrives in May, when that payment doesn’t run either.

Imagine reviewing the change that made this possible. The title of the merge request reads “Allow customers to cancel scheduled payments.” The code checks that the caller owns the schedule. It refuses to cancel a payment that’s already processing. Otherwise, it marks the schedule as cancelled. The test advances the clock past April’s due date and checks that no money moved.

What would you write in your review?

![Two payment timelines agree through April. In May the customer expects a charge, while the implementation skips it.](diagrams/two-calendars.svg)

*Figure 1. A test that ends in April cannot tell these two outcomes apart.*

There’s a question hiding in the word *payment*. Did the customer cancel one occurrence or the arrangement that produces all future occurrences? The code gives a very precise answer. The person who asked for the feature gave a different one.

In this fictional project, the original ticket actually called for cancelling the whole series. During planning, the product owner explained why customers were contacting support. They wanted to skip a month without having to set everything up again. The team changed the scope. Someone said, “Leave the rest of the schedule alone.” Everyone in the conversation understood.

Now imagine the implementation agent got that detail wrong. The reviewer never saw the conversation. Even a conscientious reviewer who opened the original ticket might find evidence that the code was right.

That’s the problem we set out to solve.

## What the reviewer inherits

We’ll use *merge request*, or MR, for the change under review. On GitHub, that’s a pull request. The reviewer might be a person, an agent, or one followed by the other. In each case, the handoff is surprisingly uneven.

The author can remember a product owner correcting a sentence, an engineer pointing out an older consumer, and a proposal abandoned after ten minutes of discussion. The reviewer gets a diff, some surrounding code and whatever made it into the description. A generated summary might say “Cancels the schedule to prevent future charges.” That accurately describes the bug.

![Ticket, clarification and implementation feed the author’s work. Only the implementation travels through a diff-only handoff.](diagrams/handoff.svg)

*Figure 2. The change in scope can disappear even when the implementation summary is accurate.*

A skilled reviewer might spot the ambiguity and ask about it. But consider what we’re asking of them. For every plausible interpretation in the code, they have to imagine which other interpretation the team might have agreed on. No amount of access to the changed lines can settle that question.

We need a reference independent of the implementation. Our first thought was to give the reviewer the spec.

## Why we hesitated to commit the spec

There’s a great deal to like about keeping a specification next to the code. You can see changes in the same review, check out a previous version and assign responsibility for keeping it current. If a team maintains an API contract that other systems rely on, those properties are worth paying for.

Our working document looked different. It included a proposed service, a list of files to inspect, a sketch of a database change and two possible meanings of cancellation. Some of that material had a useful life of about an afternoon. What promise would we be making to the next engineer who found the document a year later?

[Birgitta Böckeler’s comparison of spec-driven tools](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) gave us language for the distinction. A team can write a spec first, keep it as an anchor for future work, or go further and treat it as the source from which software is generated. [Spec Kit](https://github.com/github/spec-kit/blob/main/spec-driven.md) explores evolving specifications. [OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md) separates the description of the current system from archived changes. Each approach asks the team to decide what should remain authoritative.

![Planning notes end after implementation. An agreement spans review and becomes history. The software continues to change after merge.](diagrams/lifetimes.svg)

*Figure 3. A document can stay useful as history long after it stops describing the current product.*

[Lauren’s warning about unstructured text in codebases](https://x.com/poteto/status/2128593148456898836) sharpened another question. What happens when an agent reads all this material? A [study of repository context files](https://arxiv.org/abs/2602.11988) found no general improvement in coding task success and reported higher inference costs. It studied agents implementing changes. Whether a reviewer benefits from the agreement for one specific change remains an open question.

We’d been treating two decisions as one. We can preserve why a team made a change without routinely loading that history into every future agent’s context. For our payment example, the reviewer needs the sentence about May. They can manage without the abandoned database sketch.

## What exactly is intent?

> A description of the problem being solved, the desired observable behavior, and the boundaries within which that behavior must hold, independent of how it is implemented.

Each part earns its place. The **problem** is that customers have to call support to skip a payment. If we give them a form that opens a support ticket, we’ve added a cancellation button and left the problem intact. The **observable behavior** is that April’s charge goes away. The **boundary** is that May’s charge stays put.

Implementation independence protects the reviewer’s freedom to accept a good alternative. One engineer might store a skipped date. Another might create individual occurrences in advance and cancel a single row. If both preserve the agreement, a reviewer needs a separate engineering reason to prefer one.

Here’s the question we use when extracting intent from a plan.

**If we replaced the entire implementation tomorrow, would this requirement still need to hold?**

![A plan divides into a durable outcome, skip April and keep May, and a replaceable approach, setting a flag on one row.](diagrams/intent.svg)

*Figure 4. A single sentence in the plan can contain both a promise and a possible design.*

Sometimes a technical detail survives that question. A partner may require an existing wire format. A database index suggested to improve response time usually doesn’t survive it. If a latency budget was actually agreed, preserve the budget and its measurement conditions. Let the implementer choose the index.

## Seven questions behind a small record

We started with acceptance criteria. They’re concrete, easy to discuss and often already available in the ticket. In our example, “Given a scheduled charge, when its owner cancels it, then it never executes” sounds like a perfectly useful criterion. It still lets the faulty implementation through.

Adding May to the example fixes that particular blind spot. A general rule about preserving later occurrences also covers June, a customer cancelling a different month, and schedules whose next date hasn’t been generated yet. We want the reviewer to have both the example and the rule that makes it useful.

| Dimension | Question | What it uncovers in this change |
| --- | --- | --- |
| Purpose | What problem should disappear? | The customer can skip a charge without support. |
| Scope | Who can do what in this MR? | The owner uses the API. The dashboard follows later. |
| Behavior | What should succeed or fail? | Refuse cancellation once processing starts. |
| Invariants | What must hold across every path? | A successfully cancelled charge never executes. |
| Acceptance | Which example would distinguish two solutions? | April is skipped and May stays scheduled. |
| Constraints | What must remain compatible? | Existing payment history stays readable. |
| Non-goals | What have we deliberately excluded? | Refunds and cancelling the whole series. |

These are prompts for reading the spec. A one-line correction may need only a rule and an example. A feature spanning three MRs needs extra care. A reviewer looking at the API should know the processing state comes from an earlier change and the dashboard belongs to a later one. Otherwise a correct review of the whole feature becomes an unfair review of this MR.

We also need to say how we know each rule. Our ticket explicitly says a successfully cancelled charge never executes. From that we can derive that two concurrent attempts to cancel and execute the same charge cannot both succeed. If they did, the original promise would be false. We can’t use the same reasoning to require an email receipt. That might be a good product idea. It needs a decision.

### Why YAML?

A paragraph would explain April and May perfectly well. We wanted a reviewing agent to be able to point to the same rule as a developer, link an example to it and detect when a new revision changed the agreement. Stable identifiers and a small common structure buy us that. We chose YAML because people can read the result in a review without much punctuation. JSON could represent the same information.

Here’s the confirmed record for our fictional ticket, PAY-42. Notice the source of the second requirement. The original ticket alone couldn’t support it.

```yaml
schema_version: 1
change: PAY-42
revision: 2
status: confirmed
sources: [PAY-42, DEC-01]
purpose: Let customers stop one upcoming charge without support.
scope:
  actors: [payment owner]
  this_mr: [cancel one scheduled occurrence via the API]
  depends_on: [PAY-41 exposes the processing state]
  later: [customer dashboard]
requirements:
  - id: REQ-01
    origin: explicit
    source: PAY-42
    rule: Only the owner can cancel before processing starts.
  - id: REQ-02
    origin: explicit
    source: DEC-01
    rule: Later occurrences keep their original schedule.
invariants:
  - id: INV-01
    origin: explicit
    source: PAY-42
    rule: A successfully cancelled occurrence never executes.
  - id: INV-02
    origin: derived
    source: INV-01
    rule: Concurrent execution and cancellation cannot both succeed.
acceptance:
  - id: AC-01
    covers: [REQ-01, REQ-02, INV-01]
    given: An owner has two scheduled charges.
    when: The owner cancels the first.
    then: The first never runs and the second stays scheduled.
  - id: AC-02
    covers: [REQ-01]
    given: Processing has started.
    when: The owner attempts cancellation.
    then: Reject the request and preserve the payment state.
constraints: [Keep existing payment history readable.]
non_goals: [Refunds, cancelling a series]
open_questions: ["Which message should a repeat caller see?"]
```

The two version numbers do different jobs. A change to the record format affects `schema_version`. A new agreement about what customers can do changes `revision`. The question at the end is unresolved. It doesn’t invalidate what the team agreed about May, and it doesn’t give a reviewer grounds to insist on particular wording.

A parser can tell us if a field is missing. It cannot tell us whether the product owner ever agreed to the sentence inside it. That distinction matters even more when the author of the code is also the agent filling out the record.

## We thought we had solved it

Give a reviewer that YAML and they can catch the missing May payment. They can also accept a design that differs from the initial sketch. For a while, this seemed sufficient.

Then we played out another part of the conversation. Suppose the team is trying to prevent the payment worker and the customer from winning a race against each other.

**Agent** — “We agreed on a separate lock service yesterday. Should I add it to the deployment?”

**Developer** — “I checked the payment store this morning. It already rejects writes against an old version. Let’s use that instead. I’d rather handle a retry than operate another service.”

**Agent** — “Does the background worker check the same version?”

**Developer** — “I think so. We should check.”

The requirement hasn’t changed. A cancelled charge must never execute. Yet something valuable just happened. The team reversed a decision, accepted a cost and revealed an assumption that could make the new approach unsafe.

If we put “use version checks” in the intent, we turn a design choice into a product requirement. If we leave it in the conversation, tomorrow’s reviewer might spend half an hour arguing for the service the developer already considered. Worse, they might overlook the only question in that exchange that still needs an answer.

## The decision log

> A selective record of consequential decisions made during the development of a change, capturing the context in which they arose, the rationale behind them, and the implications they carry for the resulting implementation.

The word *selective* does a lot of work. Tools like [Entire](https://github.com/entireio/cli) can link a development session to a commit. That’s useful when a team needs to reconstruct a session. For an MR, we wanted the reader to find the few moments that might change their judgment without reading a transcript or exposing private conversation.

Our test for including an entry is simple. Would a future reviewer reasonably question this choice, suggest an alternative we already considered, or misunderstand the change without this context?

![The product decision changes the intent revision. A later engineering decision replaces a lock service while the concurrency rule stays fixed.](diagrams/decisions.svg)

*Figure 5. Two changes of mind have different consequences for the agreement.*

The payment story contains two kinds of reversal. Changing the unit of cancellation requires a new intent revision. Keep the previous wording and identify who authorized the change. Switching concurrency mechanisms leaves the product agreement intact. Keep the rejected option and its cost so a reviewer can challenge the choice on its merits.

| What happened | What the log should say |
| --- | --- |
| An agent floated an idea | Proposed, with the agent identified. Silence leaves it proposed. |
| Someone with authority chose an option | Accepted, with the stated reason and any known cost. |
| The team ruled out an option | Rejected, with a reason if one was given. |
| A later choice replaced an earlier one | Superseded, with a link to the replacement. |
| An answer is missing | Open, with the specific question. |
| A decision depends on a belief | Record the assumption separately from the accepted choice. |

A deliberately deferred feature belongs here if the reason matters to the review. A limitation that changes the promised behavior also needs to appear in intent. Leave out routine renames, abandoned debugging paths and anything sensitive. If nobody explained a decision, preserve the gap. A plausible explanation supplied after the fact is particularly hard for a reviewer to detect.

```yaml
schema_version: 1
change: PAY-42
intent_revision: 2
decisions:
  - id: DEC-01
    kind: scope_change
    status: accepted
    authority: product owner
    source: Planning clarification for PAY-42
    previous: Revision 1 covered the entire series.
    decision: Cancel only the selected occurrence.
    rationale: Customers need to skip one charge and keep the rest.
    affects: [REQ-02, AC-01]
  - id: DEC-02
    kind: technical
    status: superseded
    authority: developer
    decision: Introduce a separate lock service.
    rationale: Serialize competing requests.
    superseded_by: DEC-03
    affects: [INV-02]
  - id: DEC-03
    kind: technical
    status: accepted
    authority: developer
    decision: Use the existing version check.
    rationale: Avoid another service dependency.
    alternatives: [Separate lock service]
    trade_off: Conflicts may require a retry.
    assumption: Every execution path checks the same version.
    affects: [INV-02]
  - id: DEC-04
    kind: question
    status: open
    authority: unassigned
    question: Which message should a repeat caller see?
    affects: [REQ-01]
```

Read DEC-03 one more time. An agent summarizing this discussion might easily write “Every path checks the same version.” The difference between that sentence and “We assume every path checks the same version” is one of the strongest arguments for keeping this record. It tells the reviewer where to look next.

## Finding a home for the two records

YAML answers a question about representation. We still have to choose where to put it. We went back and forth on this, particularly over whether intent would get lost in the prose of an MR description.

A description can contain a marked section that a tool extracts reliably, provided the tool checks the boundaries and refuses ambiguous input. A separate file makes the boundary easier to see, but now a reviewer has to be able to fetch it. Neither choice prevents somebody from replacing the text after review.

| Home | Why we considered it | What we’d have to manage |
| --- | --- | --- |
| Application repository | Code and context travel in one checkout. | Future readers need to distinguish historical agreements from current rules. |
| Freeform description | Every reviewer already sees it. | An agent has to infer which sentences are binding. |
| Marked YAML in the description | A single fetch gives people and tools the same record. | Edits can remove or duplicate a section. |
| Linked attachment | An approved snapshot can travel as a file. | Permissions, replacement links and version history matter. |
| Dedicated comment | New decisions can accumulate in one place. | Comments can be buried, edited or deleted. |
| Object storage | Independent access and retention policies. | Another service to secure, fund and operate. |
| Separate repository | Native history without adding application files. | Two sets of access rights and changes to coordinate. |

The decisive question for us was who would look for these records, and when. During review, everyone has the MR open. Months later, an engineer investigating why the code preserves May can follow the change back to that same MR. Neither reader benefits much from a new storage service.

For a GitHub pilot, we’d put intent in a marked YAML block in the pull request body and link to one updateable decision comment. A stable comment is a [familiar pattern](https://github.com/marocchino/sticky-pull-request-comment). On GitLab we’d also consider a [project upload](https://docs.gitlab.com/api/project_markdown_uploads/) for intent and an [MR note](https://docs.gitlab.com/api/notes/) for decisions. Intent changes on agreement. Decisions can accumulate several times in an afternoon.

There’s a limit to this convenience. An editable comment is weak evidence of past approval. If the team needs an immutable audit trail, the choice changes. Even in a pilot, the reviewer should be able to see which version they read and know when it has changed.

Once the MR merges, we can stop maintaining its records. If, a year later, the business decides to offer whole-series cancellation, this MR will still explain why May was preserved at the time. A decision that governs future systems deserves a different home, such as a maintained architecture decision record.

## How little can we ask of the engineer?

Imagine finishing a planning session and being asked to retype everything into two templates. Most of us would put that off until the end of the day. By then, the final implementation would look inevitable and the other options would be hard to remember.

So we’d like the engineer’s first interaction with the proposed `/mr-context` skill to look something like this.

> I found two meanings of “cancel.” PAY-42 says the whole series. In planning, the product owner narrowed this to one occurrence. I’ve drafted the API change so April is skipped and May stays scheduled. The dashboard is separate. Is that the agreement?

That is a question worth answering. The developer doesn’t need to know what we called the YAML fields.

![The agent drafts from the ticket and chat, the human confirms, the agent records choices and publishes for independent review.](diagrams/workflow.svg)

*Figure 6. The engineer supplies judgment at the point where the sources disagree.*

In **capture** mode, use what’s available. That might be a Jira ticket, an approved spec, or just a conversation. Before there’s an MR, keep a private draft outside tracked files, tied to the repository and a stable change identifier. If the work moves machines, a local draft can be lost. An authorized draft MR can carry a sanitized copy across that handoff.

In **update** mode, record a decision near the point it’s made. Show only material changes to the agreement for confirmation. A skill can tell an agent what to extract when invoked. Continuous capture requires support from the host, such as a hook before a conversation is compacted. Until that exists, running the skill at a handoff is an honest starting point.

In **publish** mode, show what will be shared and with whom. A private ticket can contain customer names or commercially sensitive reasons that have no place in a public PR. Keep a safe summary, check authorization, and preserve any human edits. If two people run the command, the second should find the existing records, detect conflicting edits and avoid a duplicate comment.

And if someone first invokes the skill after coding? Reconstruct what the surviving sources support. Mark an interpretation based solely on the diff as a draft and ask the author to confirm it. A tool cannot recover the missing sentence about May from a conversation it never saw.

## Could a better briefing make a worse reviewer?

Consider a reviewer who opens the decision log first. An experienced developer has already thought through the payment race. They chose the store’s existing version check. It’s tempting to read the diff looking for that check, find it in the cancellation handler and move on.

So let’s change the order. Give the reviewer intent first. Ask what would have to happen for a customer to see “cancelled” and still be charged. Follow the worker that actually moves the money.

![A worker reads a scheduled charge before cancellation, then sends it to the provider after cancellation succeeds.](diagrams/race.svg)

*Figure 7. A possible failure trace. The cancellation handler can be correct in isolation while the worker acts on an earlier read.*

If the worker can submit an earlier snapshot without checking again, a successful version check on the cancellation write won’t settle the issue. Now read DEC-03. The assumption is exactly the one we need to investigate. The decision log also tells us why asking for a new lock service would be premature.

A useful review comment might read like this.

> **INV-02** — The worker appears to read the payment before cancellation and submit it later. Where does it ensure that a successful cancellation still prevents submission? DEC-03 depends on that check. I can see it in the API handler, but I haven’t found it on the worker path.

This gives the author a specific question to answer. It leaves them free to show an existing safeguard or propose a different solution.

For repeatable reviews, record the commit identifier and a digest of each record the reviewer actually saw. Revisit affected findings when any input changes. A digest can tell us that text differs from a trusted copy. It can’t establish who approved it.

We don’t yet know whether this sequence improves reviews. We’d compare fresh reviewers on the same changes with four briefings — the usual diff and repository, then intent alone as extra context, decisions alone, and both together. We’d also vary when reviewers see the decisions. Include cases with a missing requirement, an alternative but valid design and a confidently stated assumption that’s wrong. Count missed defects, false alarms, redundant suggestions, author interruptions, time and cost. A quieter review that misses the race would be a poor result.

## The part we’re leaving out

There’s a fourth question a reviewer could reasonably ask. What evidence do we have that the cancellation works?

Maybe the developer ran a concurrency experiment locally. Maybe the provider’s sandbox was unavailable. A CI result might already answer part of the question, while an experiment described only in conversation could vanish. Each piece of evidence has a different lifetime, and a passing result on yesterday’s commit may say very little about today’s.

For now, **we’re capturing only intent and the decision log**. The implementation already travels through Git. Reviewers should still inspect code, run tests and use available evidence. We’re deferring the design of a separate verification record until we understand how much the first two records help. Otherwise we’d have three new things to maintain and little idea which one made the difference.

## Back to May

Return to the opening review. The code is identical. The test still passes. This time the reviewer has REQ-02 and can see why a more recent clarification supersedes the old ticket.

The most useful comment on the whole MR might be a single sentence.

**“Can we advance the clock one more month?”**

That question doesn’t demand a particular architecture. It doesn’t require reading an hour of conversation. It follows directly from knowing what the customer meant by *cancel*.

Git already lets us follow the line that stopped those payments back to the change that introduced it. We’d like the person who gets there to find the sentence that should have kept May on the calendar.
