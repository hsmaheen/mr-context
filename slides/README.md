# Present or rebuild

Open index.html in a browser. The deck includes styles, SVG and the [Reveal.js](https://revealjs.com/) runtime with its MIT notice. Use the arrow keys and Esc. System font fallbacks keep the deck offline.

The original diagrams follow [Cathryn Lavery’s diagram-design](https://github.com/cathrynlavery/diagram-design) editorial palette, accessible inline SVG and labeled workflow conventions. The deck reuses the two survey illustrations in blog/what-the-diff-doesnt-tell-you/diagrams and adds diagrams for the review inputs and workflow. Rebuild after editing either shared illustration.

Edit build.py for narrative and SVG, theme.css for presentation and ../examples for YAML. Run from the repository root with Python 3.10+ and curl.

```sh
vendor=$(mktemp -d)
for file in dist/reveal.css dist/reveal.js LICENSE; do
  curl -fsSL "https://cdn.jsdelivr.net/npm/reveal.js@5.2.1/$file" -o "$vendor/${file##*/}" || exit 1
done
python3 slides/build.py "$vendor"
```

The npm package is pinned to 5.2.1. Its distributed asset headers say 5.2.0. Review the appendix page breaks after changing the examples.
