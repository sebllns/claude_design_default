# Talk Slides

HTML/CSS design system for 16:9 presentation slides.

- `project/`: the design system (brand book, tokens, components, fonts)
- `examples/talk.html`: sample deck. Print it from Chrome to get a PDF.
- `scripts/build_tokens.py`: regenerates `project/tokens.css` after a change in `project/tokens.json`. Use `--check` to only verify.

Start with [project/README.md](project/README.md).

## Sources

- Page structure: [Inria Beamer theme 2024](https://gitlab.inria.fr/gabarits), BSD 3-Clause, notice in `licenses/`. The Inria and Republique Francaise logos are not included, and this project is not affiliated with Inria.
- Palette and content components: "student conference talk slides" LaTeX template.
- Mono titles, panels and section slides: "Terminal" Beamer theme demo.
- Fonts: Inria Sans and IBM Plex Mono, SIL Open Font License 1.1, texts in `project/fonts/`.
