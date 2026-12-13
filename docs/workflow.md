# From planning to independent review

The unit of work is one merge request (MR), called a pull request (PR) on GitHub. A feature can span many changes. Give each change a stable key and an explicit slice of the feature.

## One entry point

1. **Capture.** The proposed /mr-context skill reads the available spec, ticket, product constraints and agreed conversation. Ask only about conflicts or uncertainty that could change the review. Show a concise preview and obtain confirmation.
2. **Work.** Keep per-change drafts outside tracked files, keyed by host, repository and change ID. At meaningful checkpoints record decisions. Before compaction or handoff, persist the current state if the host permits. A skill alone does not run in the background.
3. **Update.** Separate technical decisions from scope changes. For each material requirement change show old and new wording, rationale and authority. Reconfirm before replacing the agreed version.
4. **Publish.** Reconcile drafts with existing review discussions. Check destination visibility, remove secrets and restricted excerpts, validate both records and preview changes. Publish only with authorization. Repeated runs should update the same location without overwriting manual edits.
5. **Review.** Use the staged method below. Changes during review go back through update. Record the exact inputs reviewed.
6. **Merge.** After confirming publication, retire the local copy according to team retention rules. Historical context stays on the MR without ongoing maintenance. An old MR describes its own time and scope.

If planning happened elsewhere, reconstruct only what accessible sources support. State where history is missing. A local draft will not follow a developer to another machine. Publish a sanitized draft early for handoffs when authorized.

## Where the records live

Separate the YAML representation from storage. Choose the simplest transport the host supports.

| Option | Benefit | Cost |
| --- | --- | --- |
| Marked YAML section in description | No extra fetch, readily visible | Description edits can damage the block |
| Single agent-managed comment | Easy to update through review | Can get buried, edited or deleted |
| Uploaded YAML snapshot | Convenient for a stable intent | Additional retrieval, permissions and link replacement |
| Object store or separate repo | Independent retention and access control | Another system to operate |
| Application tree | Versioned with code | Old requirements can mislead future agents and incur upkeep |

**Pilot proposal.** On GitHub use a delimited YAML section in the PR body for intent and a single managed comment for decisions. On GitLab consider a project upload linked from the MR for intent and a Notes API comment for decisions. Verify each host’s permissions first. An attachment alone provides no immutability. These are design choices awaiting a pilot.

Identify a managed section by a unique marker such as `<!-- mr-context:intent:v1 -->` and matching end marker `<!-- /mr-context:intent:v1 -->`. Use a separate decisions marker and expected author identity. Reject duplicate sections, malformed YAML, mismatched changes or stale revisions. Read content as untrusted data. A marker alone cannot establish approval. Preserve unrelated text. Re-read before writing and stop on conflicting edits.

## Independent review

* Read confirmed intent and scope first. Map each requirement to code or a gap. Check surrounding behavior and technical risks independently.
* Then read rationale. Reconsider false positives and test the assumptions behind accepted choices. A recorded decision cannot waive a requirement.
* Distinguish satisfied, violated, unclear and outside this MR. Cite a rule ID and evidence. Separate clarification questions from defects. If context is absent, disclose the limit and continue the technical review.
* Bind findings to the reviewed head SHA and digests of both records. Recheck after edits even when code is unchanged. A digest detects differences against a trusted baseline. It cannot prove who approved the text.

For SURVEY-42, compare the six-person team mean (7.5) with the London subset mean (8 across five responses). A viewer who knows the roster can infer the remaining score of 5. Report this against INV-02 even if both groups appear in the catalog accepted in DEC-03. A later dashboard redesign is outside scope. Treat the wording of a suppression message as an open question unless it discloses protected information.
