# MR Context

A reviewer can see every line you changed and still miss a requirement you forgot to implement. MR Context gives a fresh reviewer two things the diff cannot reliably reconstruct.

* **Intent** describes the outcome the team agreed to, including what must never happen.
* **The decision log** explains consequential choices, alternatives, assumptions and changes to that agreement.

A developer asks to cancel one payment. The agent implements cancellation for the entire series. The diff might look internally consistent. One sentence in the agreed intent makes the error obvious.

**Start here** · [What the Diff Doesn't Tell You](blog/what-the-diff-doesnt-tell-you/article.md) · [Offline article](blog/README.md) · [Presentation](slides/index.html) · [Workflow](docs/workflow.md) · [Agent handoff](HANDOFF.md)

Download the HTML with GitHub’s **Download raw file** button and open it locally. The [Reveal.js](https://revealjs.com/) deck works offline. Use arrow keys to navigate and Esc for the overview.

## Try the idea in one conversation

Give a coding agent the [skill instructions](skills/mr-context/SKILL.md) and an existing plan or ticket. Ask it to capture intent. Confirm the summary, then explain a material change. Ask for an updated preview. Compare the result with this fictional payment example.

| Read | Inspect |
| --- | --- |
| [What counts as intent](docs/intent.md) | [intent.yaml](examples/intent.yaml) |
| [What earns a decision entry](docs/decisions.md) | [decisions.yaml](examples/decisions.yaml) |
| [Storage and independent review](docs/workflow.md) | [Prior work and evaluation](docs/research.md) |

## Project status

Design proposal and portable skill instructions. The proposed command is `/mr-context`. Host integrations, automated capture, publication and review checks are future work. The examples live here to explain the design. Adopting teams can keep individual change records out of their application trees.

The goal is zero duplicate writing. Engineers supply judgment when a source is unclear or an agreement changes. The agent handles extraction and formatting.

[MIT license](LICENSE) · [Slide build and credits](slides/README.md)
