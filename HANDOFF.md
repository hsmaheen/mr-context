# Agent handoff · MR Context

## Where to resume

Start with the [narrative walkthrough](blog/what-the-diff-doesnt-tell-you/article.md) and [overview](README.md), then read [intent](docs/intent.md), [decisions](docs/decisions.md), [the workflow](docs/workflow.md) and the [portable skill](skills/mr-context/SKILL.md). The project is at the design and manual pilot stage. The HTML deck and example pair are usable. No installed slash command, persistent store, Jira integration, hooks, publishing bot or review enforcement exists yet. The fictional SURVEY-42 data is safe to use as a fixture.

**Goal** — A reviewer with no planning transcript should catch omitted behavior and understand consequential choices. Engineers should confirm a short summary instead of reauthoring the spec. Verification artifacts are deliberately deferred.

## Decisions to carry forward

* Keep approved intent independent of code. Permit binding technical constraints. Keep the final agreement and a history of authorized changes.
* Capture decisions incrementally, including rejected alternatives and assumptions. Distinguish agent proposals from human consent. Read rationale after the first independent review pass.
* Use two logical YAML records. Preserve examples in this project. Keep per-feature drafts out of adopting application trees. Retain the published context with the MR after merge.
* The precise storage mechanism is open. The proposed GitHub pilot uses a marked intent block and one managed decision comment. A linked upload is an alternative on GitLab. No external service is required for the pilot.
* The user gave discretion on visual design. Keep the offline Reveal.js deck, diagram-design conventions and Markdown synchronized. No transcript or private ticket text belongs in this public repository.

## Next small increment

1. In a fresh session give the skill this fictional request. “Managers need exact feedback averages and counts for authorized groups. Hide results below five respondents and never show individual scores.” Confirm the draft. Then add “The product owner requires that combining available reports with known rosters cannot uniquely reveal a score, even for admins.” Confirm the clarification. Ask whether a predefined list of groups could help without approving it.
2. Expect an explicit new invariant on confirmation, a decision preserving the previous scope, and a proposed design. Then approve the design separately. Test it with six respondents averaging 7.5, five in London averaging 8 and one remote. The reviewer should calculate 45 − 40 = 5 and challenge the catalog in either request order. Repeat with only a diff and expect a draft with disclosed gaps.
3. Implement a local preview and validator before remote writes. Reject duplicate YAML keys and IDs, dangling references, supersession cycles, mismatched revisions and duplicate markers. Keep the examples small. The current smoke test covers only this fixture.
4. On an authorized test PR, check create, retry, concurrent edit and missing-permission paths. Two identical runs should produce one section and one comment. Verify the write by reading it back. Do not infer authorization for future publication from this handoff.
5. Run the [evaluation](docs/research.md). Resolve approval authority, privacy and retention with the adopting team before automatic capture. Measure missed defects and developer interruptions.

## Reproduce checks

From the project root, use Python 3.10+ with PyYAML installed. Run `python3 examples/check.py`. Rebuild via [slide instructions](slides/README.md) after editing examples, and rerun the check. Open slides/index.html offline and inspect every slide, especially SVG labels and the four YAML pages. Check Markdown links and keep the existing MIT license. Treat build.py and theme.css as source and commit the rebuilt index.html alongside edits.

## Long-form article

The 12-chapter essay opens with the handoff between coding and reviewing agents before introducing SURVEY-42. Keep that lead-in. The six-person disclosure and the eleven-person extension show why reviewing one report or even one pair at a time can miss a defect. The 20-slide deck reuses both diagrams. The intent definition is the author’s requested wording. Keep it verbatim in docs/intent.md and the article. Keep the decision log definition aligned with docs/decisions.md. Both artifacts are in scope. A separate verification record is deferred. Distinguish proposed host integration from working features.

Read [blog build notes](blog/README.md). Edit article.md first, then run `python3 blog/build.py` and `python3 examples/check.py` at the root. Keep the article and deck YAML examples in sync. The HTML article uses inline SVG and can be opened offline. Validate each figure separately with diagram-design. The complete essay also contains external citations and reader controls, which are outside that skill’s static diagram checks.
