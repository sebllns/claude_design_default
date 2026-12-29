# Talk Slides

Sober 16:9 slides for technical and academic talks. One idea per slide, readable from the back of the room.

## Principles

- **Structure first.** Every content slide has the same header, body and footer positions.
- **Few colors.** Ink and paper carry the content. Teal structures, amber points at one thing.
- **Flat.** No gradients or soft shadows. Only panels have a shadow, and it is hard.
- **Text size is fixed.** When content does not fit, split the slide.

## Writing

- Titles in sentence case, on one line, without a final period. Prefer the finding to the topic: "Caching halves the latency" rather than "Results".
- Short phrases in lists, full sentences in alerts and banners.
- Always give units, and the source of external data.

## Color

- `ink` on `paper` is the default. Title, section and closing slides reverse it.
- `teal` marks structure: corner angle, block titles, first series. As text on `mist`, use it at 24px and above only.
- `amber` marks one element per slide, besides the progress dot. Text on `amber` is always `ink`, and `amber` is never a text color on a light background.
- `mist` fills boxes, `grey` is for secondary text, `grid` is for chart gridlines and separators only.

## Typography

- IBM Plex Mono (`font-mono`) for titles, labels, numbers and code.
- Inria Sans (`font-sans`) for everything that is read as sentences.
- Body text is 26px on the 1280 x 720 canvas. Nothing goes below 18px.

## Layout

- Canvas: 1280 x 720 px. Margins: `margin-x` (5%) and `margin-y` (7%).
- Titles and body text share one left edge, at `margin-x` plus `angle`.
- The body sits between the header and the footer rule, centered vertically.
- `space-3` separates stacked elements, `space-4` separates columns.

## Shapes and marks

- Square corners for boxes, `radius-sm` for diagram nodes, `radius-md` for stat cards.
- Two signature marks: the corner angle on content slides, the teal and amber bar on dark slides.
- There is no icon set and no logo. Use the logo slots of the title slide and the footer for your own.

## Use

Load the two stylesheets, then copy the markup of a component from its `preview.html`:

```html
<link rel="stylesheet" href="project/tokens.css">
<link rel="stylesheet" href="project/components/bundle.css">
```

Slides are `section.slide` elements. Outside a slide, wrap elements in `.ts` to get the base text styles.
