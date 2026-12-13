# Engineering notes

## [What the Diff Doesn't Tell You](what-the-diff-doesnt-tell-you/article.md)

A manager sees two anonymous feedback reports. Both pass the minimum group size check. How does the manager know the remote employee’s exact score?

A 20-minute essay about preserving intent and consequential decisions across a review. It follows one fictional change through planning, implementation and independent review, including two complete YAML records and seven original illustrations.

[Read on GitHub](what-the-diff-doesnt-tell-you/article.md) · [HTML file](what-the-diff-doesnt-tell-you/index.html)

Use **Download raw file** on the HTML file, then open it in a browser. The standalone edition has a chapter menu, light and dark themes, a reading progress bar and YAML copy controls. On a phone, tap a diagram to enlarge it and scroll sideways. The article works offline. Following a citation opens the external source.

## Rebuild the offline edition

Edit article.md, the original SVG files under diagrams/ and template.html as needed. Keep the two YAML blocks identical to the examples in the repository. Build with Python 3.10+ and Pandoc 3.1.11.1 from the repository root.

```sh
python3 blog/build.py
```

The builder uses GitHub Flavored Markdown, checks the example blocks, and embeds the seven SVGs and all styles and scripts. Only build reviewed sources. Commit index.html alongside the source. Before publishing, check the chapter count, title, reading time, links, narrow tables, theme control and offline viewing.

The diagrams follow [diagram-design](https://github.com/cathrynlavery/diagram-design) conventions. The HTML essay is independent of the [Reveal.js presentation](../slides/README.md).
