# What the Diff Doesn't Tell You

*Preserving intent and engineering decisions in agent-driven software development.*

## The conversation the reviewer never saw

You’ve spent an hour working through a feature with a coding agent. Halfway through, it asks a question that makes you reconsider the plan. You explain why the obvious solution won’t work. The agent suggests an alternative. You agree, it writes the code, and you open a merge request.

Then you ask a second agent to review it.

That reviewer can read every line of code you changed. **How would it know what made you change your mind?**

A good review depends on the answer. Sometimes the most important thing to check is a requirement that came up once, thirty minutes into a conversation. If the author overlooks it, the implementation and the tests can agree perfectly with each other. The reviewer has to spot something missing from both.

We wanted to know how little of that hour we could carry forward and still give a fresh reviewer a fair shot. We settled on two things worth trying — the **intent** the team agreed on and a **decision log** explaining the choices that shaped the work.

To see why we need both, take the reviewer’s seat for a moment. The feature on your screen promises anonymous employee feedback.

### The sixth response

A manager opens the results of an anonymous employee survey. The question is simple. “On a scale of one to ten, how supported do you feel at work?”

All six people on the team answered. The average is 7.5.

The manager switches to the London view. Five responses, average 8. The manager knows the team well. Five people work in London. One works remotely.

What did the remote employee say?

![The same five London responses appear in two groups. Multiplying the exact means by their counts gives totals of 45 and 40. The one remaining response is 5.](diagrams/sixth-response.svg)

*Figure 1. The manager learns an individual score from two reports that each clear the five-person threshold.*

The dashboard never displayed an individual response. Nobody bypassed an access check. The manager used two ordinary views, both available from the same menu.

Now imagine reviewing the code that made this possible. It checks that the manager has access to the group. It suppresses results below five respondents. It returns just a count and an exact mean. The tests cover four people, five people and a manager trying to view someone else’s team. All of them pass.

**Where would you leave a review comment?**

There’s no suspicious line that prints a name next to a score. The disclosure lives in the relationship between two correct calculations. Statisticians call this a *differencing attack*. The trick is that the five London scores, whatever their values, contribute exactly the same amount to both totals. Subtract 40 from 45 and only one score remains.

In our fictional project, someone raised this very concern while planning the feature. By the time the change reached review, that conversation was gone.

## What the reviewer inherits

Look at the same handoff from the author’s side. What could they have put in the merge request (MR), or pull request on GitHub, to help a reviewer spot the disclosure?

In the original ticket, SURVEY-42, the product owner asked for anonymous feedback reports with a minimum of five responses. An engineer asked whether the existing analytics filters would do. That prompted a clarification. A manager must never be able to reconstruct a person’s score by comparing reports, even when every group is large enough to display.

The author heard that clarification. The reviewer saw a ticket, a diff and a generated summary saying “Enforces the five-response minimum for anonymous reporting.” Every word about the threshold was accurate.

![The ticket and code reach the reviewer. The clarification about comparing groups stays in the conversation.](diagrams/handoff.svg)

*Figure 2. An accurate summary of the implementation can still omit the most important agreement.*

A reviewer familiar with disclosure risks might catch the problem on sight. Another might ask whether an administrator can see smaller groups or whether the scores are rounded. Those are excellent questions. But why make every reviewer rediscover a constraint the team already established?

We need a reference independent of the implementation. Our first thought was to give the reviewer the spec.

## Why we hesitated to commit the spec

There’s a great deal to like about keeping a specification next to the code. You can see changes in the same review, check out a previous version and assign responsibility for keeping it current. If a team maintains an API contract that other systems rely on, those properties are worth paying for.

Our working document looked different. It included a sketch of the dashboard, a proposed database query, a list of filters, and two competing ideas about how much flexibility managers needed. Some of that material had a useful life of about an afternoon. What promise would we be making to the next engineer who found the document a year later?

[Birgitta Böckeler’s comparison of spec-driven tools](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) gave us language for the distinction. A team can write a spec first, keep it as an anchor for future work, or go further and treat it as the source from which software is generated. [Spec Kit](https://github.com/github/spec-kit/blob/main/spec-driven.md) explores evolving specifications. [OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md) separates the description of the current system from archived changes. Each approach asks the team to decide what should remain authoritative.

![Planning notes end after implementation. An agreement spans review and becomes history. The software continues to change after merge.](diagrams/lifetimes.svg)

*Figure 3. A document can stay useful as history long after it stops describing the current product.*

[Lauren’s warning about unstructured text in codebases](https://x.com/poteto/status/2128593148456898836) sharpened another question. What happens when an agent reads all this material? A [study of repository context files](https://arxiv.org/abs/2602.11988) found no general improvement in coding task success and reported higher inference costs. It studied agents implementing changes. Whether a reviewer benefits from the agreement for one specific change remains an open question.

We’d been treating two decisions as one. We can preserve why a team made a change without routinely loading that history into every future agent’s context. For our survey, the reviewer needs the sentence about comparing groups. They can manage without the abandoned database sketch.

## What exactly is intent?

> A description of the problem being solved, the desired observable behavior, and the boundaries within which that behavior must hold, independent of how it is implemented.

Each part earns its place. The **problem** is that managers need candid feedback and employees need to trust the survey. The **observable behavior** is that an authorized manager sees a count and an exact mean for a safe group. The **boundary** is what that same manager can learn by going back to the menu and choosing another report.

Suppose an agent responded to the privacy concern by suppressing every result. It would protect the sixth employee beautifully. It would also make the product useless. Capturing the positive outcome alongside the constraint gives a reviewer grounds to reject that solution, too.

Implementation independence leaves room for different designs. One team could offer a small set of carefully checked reports. Another could support a larger set and withhold unsafe combinations. Each would have to show that its approach protects individuals and still gives managers useful information.

Here’s the question we use when extracting intent from a plan.

**If we replaced the entire implementation tomorrow, would this requirement still need to hold?**

![A plan splits into the obligation to protect scores across reports and one approach, a fixed menu of groups.](diagrams/intent.svg)

*Figure 4. A single sentence in the plan can contain both a promise and a possible design.*

Sometimes a technical constraint survives that question. In this fictional company the contract requires exact published averages. Adding random noise to those averages would break that agreement. A dropdown menu, on the other hand, is replaceable. It belongs in the design discussion.

## Seven questions behind a small record

We started with acceptance criteria. They’re concrete, easy to discuss and often already in the ticket. Try reviewing the opening example against three of them. Suppress four responses. Release a safe group of five. Never display an individual row.

Our faulty implementation passes all three. Adding a test for the London comparison catches this particular error. But what about a team spread across three offices? A general rule gives the reviewer a reason to keep exploring after the example passes.

| Dimension | Question | What it uncovers in this change |
| --- | --- | --- |
| Purpose | What do people need? | Managers can understand sentiment and employees can answer candidly. |
| Scope | Which people and reports are in play? | Authorized viewers of one closed survey. The dashboard redesign comes later. |
| Behavior | What should a manager see? | Counts and exact means for safe groups. Suppression below five respondents. |
| Invariants | What must hold across all permitted views? | No direct disclosure or unique reconstruction of a score, even for administrators. |
| Acceptance | What would distinguish two solutions? | Request both the team and London views, in either order. |
| Constraints | Which limits bind the design? | Published figures must be exact. |
| Non-goals | What are we deliberately excluding? | Individual performance reviews and arbitrary filter combinations. |

These are prompts for reading the spec. A small change may need only a rule and an example. Here the scope deserves special care. We assume the manager knows the group rosters and that each employee answers once in a closed survey. We want to prevent a viewer from deducing an exact score from that knowledge and the reports they can access. A claim about every possible outside source of information would go much further than this agreement.

We also need to say how we know each rule. The five-person minimum comes from the ticket. The rule about reconstruction comes from the product owner’s clarification. Both are **explicit**. It would be a mistake to mark the second rule as a logical consequence of the first. Our opening example proves otherwise.

One implication we *can* derive is that the order of the requests cannot justify disclosing both totals. Subtraction works whichever report the manager opened first. By contrast, we can’t deduce the exact wording that should appear in place of a withheld report. That remains a question.

### Why YAML?

A paragraph would explain the London comparison perfectly well. We wanted a reviewing agent to be able to point to the same rule as a developer, link an example to it and detect when a new revision changed the agreement. Stable identifiers and a small common structure buy us that. We chose YAML because people can read the result in a review without much punctuation. JSON could represent the same information.

Here’s the confirmed agreement for SURVEY-42. Notice where the second invariant comes from. The ticket alone couldn’t support it.

```yaml
schema_version: 1
change: SURVEY-42
revision: 2
status: confirmed
sources: [SURVEY-42, DEC-01]
purpose: Let managers understand sentiment while protecting anonymity.
scope:
  actors: [authorized managers]
  this_mr: [aggregate reports for one closed survey]
  depends_on: [SURVEY-41 supplies group membership]
  later: [dashboard redesign]
requirements:
  - id: REQ-01
    origin: explicit
    source: SURVEY-42
    rule: Show counts and exact means for authorized, safe groups.
  - id: REQ-02
    origin: explicit
    source: SURVEY-42
    rule: Suppress results with fewer than five respondents.
invariants:
  - id: INV-01
    origin: explicit
    source: SURVEY-42
    rule: Never return individual scores to any reporting role.
  - id: INV-02
    origin: explicit
    source: DEC-01
    rule: No role can uniquely infer a score from reports and known rosters.
acceptance:
  - id: AC-01
    covers: [REQ-01, REQ-02, INV-01]
    given: A safe five-person group and a separate group of four.
    when: An authorized manager requests both reports.
    then: Show only the count and mean for the safe group of five.
  - id: AC-02
    covers: [INV-02]
    given: All six respond and five are in London.
    when: A manager requests both exact means in either order.
    then: Withhold enough information to protect the sixth score.
constraints: [Publish only exact aggregates, no administrator bypass]
non_goals: [Individual performance assessment, arbitrary filter combinations]
open_questions: ["How should we explain a withheld report?"]
```

The two version numbers do different jobs. A change to the record format affects `schema_version`. The clarification about what viewers can infer changes `revision`. The open question about wording leaves the anonymity promise in force.

A parser can tell us if a field is missing. It cannot tell us whether the product owner ever agreed to the sentence inside it. That distinction matters even more when the author of the code is also the agent filling out the record.

## We thought we had solved it

Give a reviewer that YAML and they can catch the London problem. For a while, this seemed sufficient.

Then we played out a different part of the conversation. The team has to decide what goes into the reporting menu.

**Agent** — “We planned to reuse the analytics panel. It lets managers combine location, job title and department. Are we keeping it?”

**Developer** — “I’d drop the custom filters. We considered adding noise, but customers need exact figures. Let’s give managers a predefined list of groups instead. At least we can review the combinations.”

**Agent** — “Has someone checked that the groups on that list are safe together?”

**Developer** — “I think so. We should check.”

The product promise hasn’t changed. Yet the developer has reversed a choice, accepted a cost and revealed an assumption worth testing.

If we put “use a predefined list” in the intent, we turn the developer’s preferred solution into a product requirement. If we leave it in the conversation, a reviewer may spend half an hour proposing the analytics component the team already considered. Worse, they may overlook the question nobody answered.

## The decision log

> A selective record of consequential decisions made during the development of a change, capturing the context in which they arose, the rationale behind them, and the implications they carry for the resulting implementation.

The word *selective* does a lot of work. Tools like [Entire](https://github.com/entireio/cli) can link a development session to a commit. That’s useful when a team needs to reconstruct a session. For an MR, we wanted the reader to find the few moments that might change their judgment without reading a transcript or exposing private conversation.

Our test for including an entry is simple. Would a future reviewer reasonably question this choice, suggest an alternative we already considered, or misunderstand the change without this context?

![A product clarification changes the intent revision. Switching from unrestricted filters to a catalog changes the approach while INV-02 stays fixed.](diagrams/decisions.svg)

*Figure 5. Clarifying the privacy promise changes intent. Choosing a menu changes the design.*

Expanding the guarantee from one report to everything a viewer can learn requires a new intent revision. Keep the previous wording and identify who authorized the clarification. Switching to a smaller catalog leaves that guarantee intact. Keep the reason for the switch and the cost to managers who now have fewer ways to explore results.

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
change: SURVEY-42
intent_revision: 2
decisions:
  - id: DEC-01
    kind: scope_change
    status: accepted
    authority: product owner
    source: Planning clarification for SURVEY-42
    previous: Revision 1 considered each report in isolation.
    decision: Protect scores across all reports available to a viewer.
    rationale: A manager can compare totals using known team rosters.
    affects: [INV-02, AC-02]
  - id: DEC-02
    kind: technical
    status: superseded
    authority: developer
    decision: Reuse the unrestricted analytics filters.
    rationale: Let managers explore results with existing controls.
    superseded_by: DEC-03
    affects: [REQ-01, INV-02]
  - id: DEC-03
    kind: technical
    status: accepted
    authority: developer
    decision: Limit reports to predefined groups.
    rationale: A finite catalog makes combinations easier to review.
    alternatives: [Unrestricted filters, noisy averages]
    trade_off: Fewer breakdowns. Noise conflicts with exact reporting.
    assumption: The approved catalog is safe when viewed together.
    affects: [REQ-01, INV-02]
  - id: DEC-04
    kind: question
    status: open
    authority: unassigned
    question: How should we explain a withheld report?
    affects: [REQ-02, INV-02]
```

Read DEC-03 one more time. An agent could easily summarize it as “The catalog has been checked for unsafe combinations.” The developer said, “I think so.” That small difference could change where the reviewer spends their next ten minutes.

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

The decisive question for us was who would look for these records, and when. During review, everyone has the MR open. Months later, an engineer investigating why managers can’t freely combine filters can follow the change back to that same MR. Neither reader benefits much from a new storage service.

For a GitHub pilot, we’d put intent in a marked YAML block in the pull request body and link to one updateable decision comment. A stable comment is a [familiar pattern](https://github.com/marocchino/sticky-pull-request-comment). On GitLab we’d also consider a [project upload](https://docs.gitlab.com/api/project_markdown_uploads/) for intent and an [MR note](https://docs.gitlab.com/api/notes/) for decisions. Intent changes on agreement. Decisions can accumulate several times in an afternoon.

There’s a limit to this convenience. An editable comment is weak evidence of past approval. If the team needs an immutable audit trail, the choice changes. Even in a pilot, the reviewer should be able to see which version they read and know when it has changed.

Once the MR merges, we can stop maintaining its records. If the company negotiates a different reporting contract next year, the old MR will still explain why the team rejected noisy averages at the time. A decision governing future systems deserves a different home, such as a maintained architecture decision record.

## How little can we ask of the engineer?

Imagine finishing a planning session and being asked to retype everything into two templates. Most of us would put that off until the end of the day. By then, the final implementation would look inevitable and the other options would be hard to remember.

So we’d like the engineer’s first interaction with the proposed `/mr-context` skill to look something like this.

> SURVEY-42 mentions a five-response minimum. In planning, the product owner also ruled out learning a score by comparing reports. I’ve included both rules for every reporting role and kept the dashboard redesign separate. Is that the agreement?

That is a question worth answering. The developer doesn’t need to know what we called the YAML fields.

![The agent drafts from the ticket and chat, the human confirms, the agent records choices and publishes for independent review.](diagrams/workflow.svg)

*Figure 6. The engineer supplies judgment at the point where the sources disagree.*

In **capture** mode, use what’s available. That might be a Jira ticket, an approved spec, or just a conversation. Before there’s an MR, keep a private draft outside tracked files, tied to the repository and a stable change identifier. If the work moves machines, a local draft can be lost. An authorized draft MR can carry a sanitized copy across that handoff.

In **update** mode, record a decision near the point it’s made. Show only material changes to the agreement for confirmation. A skill can tell an agent what to extract when invoked. Continuous capture requires support from the host, such as a hook before a conversation is compacted. Until that exists, running the skill at a handoff is an honest starting point.

In **publish** mode, show what will be shared and with whom. A private ticket can contain real survey responses or identifiable group rosters that have no place in a public PR. Keep a safe summary, check authorization, and preserve any human edits. If two people run the command, the second should find the existing records, detect conflicting edits and avoid a duplicate comment.

And if someone first invokes the skill after coding? Reconstruct what the surviving sources support. Mark an interpretation based solely on the diff as a draft and ask the author to confirm it. A tool cannot recover the missing sentence about comparisons from a conversation it never saw.

## Could a better briefing make a worse reviewer?

Consider a reviewer who opens the decision log first. An experienced developer considered the disclosure risk and chose a fixed catalog. The reviewer checks that users can’t create custom filters, sees that the choices are predefined and moves on.

So let’s change the order. Read the intent first. Before consulting the rationale, try to break the guarantee. The obvious fix for our opening example is to check every pair of nested groups for a difference of one. Would that be enough?

Imagine a different team of eleven. Five people work in London, five in Bristol and one remotely. Everyone responded. The manager sees an exact mean of 8 for the team, 8 for London and 9 for Bristol. Neither city differs from the full team by one person. Each city leaves six people outside its group.

![Three totals isolate one score. The whole team contributes 88 points, London 40 and Bristol 45, leaving 3 for the remote respondent.](diagrams/three-reports.svg)

*Figure 7. A check of nested pairs misses the combination of three reports.*

The manager can still calculate **88 − 40 − 45 = 3**. Now read DEC-03. The finite catalog makes combinations easier to inspect. It gives us no evidence that anyone inspected this one. Even disjoint groups deserve scrutiny. On a ten-point scale, a group average of ten tells the viewer how every member answered.

A useful review comment might read like this.

> **INV-02** — Can the same manager see the team total and both city breakdowns? For eleven respondents split 5, 5 and 1, those three reports reveal the last person’s score. DEC-03 assumes the catalog is safe together. Where do we check that combination?

This gives the author a specific question to answer. It leaves them free to show an existing safeguard or propose a different solution.

For repeatable reviews, record the commit identifier and a digest of each record the reviewer actually saw. Revisit affected findings when any input changes. A digest can tell us that text differs from a trusted copy. It can’t establish who approved it.

We don’t yet know whether this sequence improves reviews. We’d compare fresh reviewers on the same changes with four briefings — the usual diff and repository, then intent alone as extra context, decisions alone, and both together. We’d also vary when reviewers see the decisions. Include cases with a missing requirement, an alternative but valid design and a confidently stated assumption that’s wrong. Count missed defects, false alarms, redundant suggestions, author interruptions, time and cost. A quieter review that misses the disclosure would be a poor result.

## The part we’re leaving out

There’s a fourth question a reviewer could reasonably ask. What evidence do we have that this catalog protects employees?

Maybe the developer ran a local experiment on synthetic rosters. Maybe the test data lacked a team split across multiple locations. A CI result might already answer part of the question, while an experiment described only in conversation could vanish. Each piece of evidence has a different lifetime, and a passing result on yesterday’s catalog may say very little about today’s.

For now, **we’re capturing only intent and the decision log**. The implementation already travels through Git. Reviewers should still inspect code, run tests and use available evidence. We’re deferring the design of a separate verification record until we understand how much the first two records help. Otherwise we’d have three new things to maintain and little idea which one made the difference.

## Back to the sixth response

Return to the opening review. The access check is correct. The arithmetic is correct. The four-person test still passes. This time the reviewer knows why the product owner objected to arbitrary filtering and which assumption the team made in choosing the replacement.

The most useful comment on the whole MR might be a single question.

**“What can the manager learn by opening both?”**

A person filling out a survey has little reason to care whether the reporting code uses a fixed catalog, a custom query or a clever suppression rule. They care whether their manager can work out that they answered five.

Git can take us back to the line that calculates an average. We’d like the next person who gets there to know what the team promised the person behind it.
