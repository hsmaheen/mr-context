# Prior work and what remains unproven

The question is whether targeted information helps a reviewer detect omitted behavior without encouraging deference to the author.

* [Lauren’s post](https://x.com/poteto/status/2128593148456898836) warns about unstructured text in codebases and recommends evaluations. It does not establish a universal prohibition on specs.
* [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) finds no general success gain from repository context files and reports higher inference costs. Those experiments concern coding tasks. They do not test this MR workflow.
* [Birgitta Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) distinguishes spec-first, spec-anchored and spec-as-source approaches. Our design allows a planning spec to expire. [Spec Kit](https://github.com/github/spec-kit/blob/main/spec-driven.md) explores evolving specifications. [OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md) archives change context and separates it from current behavior.
* [Swift Evolution](https://github.com/swiftlang/swift-evolution) and [Go proposals](https://github.com/golang/proposal) demonstrate ways to discuss design separately from application changes.
* [Entire](https://github.com/entireio/cli) links session checkpoints to commits. Selective extraction avoids publishing entire transcripts. [OpenSpec’s design template](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/templates/design.md) records rationale and alternatives.
* [Sticky PR comments](https://github.com/marocchino/sticky-pull-request-comment), [GitHub issue comments](https://docs.github.com/en/rest/issues/comments) and [GitLab notes](https://docs.gitlab.com/api/notes/) provide precedents for maintaining one comment. [GitLab uploads](https://docs.gitlab.com/api/project_markdown_uploads/) offer another transport.

## Proposed evaluation

Use the same historical or seeded changes with independent human labels. Include an omitted exception, a legitimate alternative design, misleading rationale and a split feature. Hold model, repository access, diff and budget constant. Start each review with fresh context.

Compare baseline, intent only, decisions only and both. For both, also vary when decisions become visible. Score missed requirements found, technical defects, false positives, redundant suggestions, human agreement, cost and latency. Measure author effort and unsupported requirements introduced during extraction. Reject any design that hides serious defects through deference to an accepted decision.

Open questions include how much context reviewers need, who can authorize changes, what survives session loss and which hosting surfaces teams can trust. A separate verification evidence artifact remains deferred.

## A concrete pilot case

Use synthetic SURVEY-42 data. Seed a defect that checks the five-response minimum for each report but allows a viewer to compare the exact totals of the full team and its five London members. Include a second case with different group names and sizes to test whether reviewers generalize beyond the example. Count a finding when the reviewer explains who can derive which individual score and why. Include a safe case where the second disclosure is prevented, plus a broken implementation that suppresses every report. A successful reviewer should also notice lost utility.
