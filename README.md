# MR Context

A reviewer can see every line you changed and still miss a requirement you forgot to implement. MR Context gives a fresh reviewer two things the diff cannot reliably reconstruct.

* **Intent** describes the outcome the team agreed to, including what must never happen.
* **The decision log** explains consequential choices, alternatives, assumptions and changes to that agreement.

A manager sees two survey averages. All six employees answered the same question. Their average score is 7.5. The five London respondents average 8. Both reports clear the five-person minimum. Yet the manager knows exactly what the only remote employee submitted.

**6 × 7.5 − 5 × 8 = 5.** Each report passed review in isolation. The promise of anonymity applies to what the manager can learn from both reports together.

**Start here** · [What the Diff Doesn't Tell You](blog/what-the-diff-doesnt-tell-you/article.md) · [Offline article](blog/README.md) · [Presentation](slides/index.html) · [Workflow](docs/workflow.md) · [Agent handoff](HANDOFF.md)

Download the HTML with GitHub’s **Download raw file** button and open it locally. The [Reveal.js](https://revealjs.com/) deck works offline. Use arrow keys to navigate and Esc for the overview.

## Try the idea in one conversation

Give a coding agent the [skill instructions](skills/mr-context/SKILL.md) and the first version of the survey request. Confirm the five-person rule, then clarify that comparing reports must never reveal an individual score. Ask it to update the agreement and record the reason. Compare the result with this fictional employee feedback example.

| Read | Inspect |
| --- | --- |
| [What counts as intent](docs/intent.md) | [intent.yaml](examples/intent.yaml) |
| [What earns a decision entry](docs/decisions.md) | [decisions.yaml](examples/decisions.yaml) |
| [Storage and independent review](docs/workflow.md) | [Prior work and evaluation](docs/research.md) |

## Project status

Design proposal and portable skill instructions. The proposed command is `/mr-context`. Host integrations, automated capture, publication and review checks are future work. The examples live here to explain the design. Adopting teams can keep individual change records out of their application trees.

The goal is zero duplicate writing. Engineers supply judgment when a source is unclear or an agreement changes. The agent handles extraction and formatting.

[MIT license](LICENSE) · [Slide build and credits](slides/README.md)
