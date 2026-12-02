# Design rules

## Precedence
User instructions, then a named theme or skill the user supplied, then these defaults. A named theme overrides the "avoid" list below (for example a dark purple container theme may use two accents and one glow). Apply it faithfully, at the intensity a projector can carry, and never at the cost of the 16px, contrast or reduced-motion rules.

## Theme brief (fill in, or propose one in two lines and confirm)
- **Mood** from the topic's own world: its materials, vocabulary, tools.
- **Palette:** 4 to 6 named hex values, **exactly one accent**, with light and dark values. Status colors (ok, error, warning) are separate tokens.
- **Type:** one or two faces with clear roles (display and body). System font stacks only. Define a scale and keep it.
- **Shape:** one radius, one border weight, one spacing rhythm. No shadows except the tactile button.
- If the user gives no theme, propose a named theme (name, palette hex, fonts) in three lines before building. If they do not answer, continue with it.

## Process (from frontend-design)
1. State one visual thesis in a sentence (for example "a field notebook: paper, ink, one red pencil").
2. Define the tokens before writing any slide.
3. Give every slide one focal point and one job.
4. Critique pass: for each reflex default (cream and terracotta, near-black with acid green, identical soft cards, gradient washes, all-caps tracked eyebrows, one-word accents in headlines, icon tiles, numbered markers with no meaning), say what you chose instead.

## Quality gates (from no-ai-design-slop)
Judge the visible result, not the tool that made it. For each suspect element: name it, say its job, remove it mentally. If clarity survives or improves, delete it. Check:
- **System:** one type scale, one spacing rhythm, one radius.
- **Hierarchy:** the main point is obvious without decorative labels.
- **Composition:** alignment, balance and proximity are intentional at 1280x720 and on a phone.
- **Color:** every glow, border or fill has a role.
- **Truth:** no invented metrics, proof, quotes or screens. Diagrams show the real concept.
- **Interaction and access:** focus-visible, labels, reduced motion, 3:1 contrast for the scrollbar thumb, 4.5:1 for text.

## Layout
- Prefer two columns or balanced grids. Use proximity and hierarchy before borders.
- Grid children get `min-width:0`; use `minmax(0,1fr)`.
- Code beside output: a fixed-height `.row`; code card is a flex column with a fixed header and a scrolling `<pre>`; extra content scrolls inside its panel, never pushes content off the slide.
- Never let an image's natural height control a card. Cap the height and use `object-fit: cover`.

## SVG
- Author at a viewBox width of about 480 with font-size 17 or more user units. Full-width diagrams may use a viewBox up to about 760.
- Rendered size = font-size x scale. A `max-height` cap lowers the scale, so check the rendered size (the verifier does).
- Use the `sv-*` classes so diagrams follow light and dark. Give each SVG a `<title>` or `aria-label`.
- Replace source stock photos with an inline SVG of the concept. Never invent image URLs.
- On narrow screens the shell makes wide diagrams scroll inside their own box at full text size.

## Motion and controls
- Slide change: 350ms fade plus a directional slide with a custom ease-out; never `transition: all`. Reduced motion keeps the fade and drops movement.
- Motion must explain something (direction, state change). No decorative entrances.
- Hover only inside `@media (hover:hover) and (pointer:fine)`.
- Buttons press down 4px as their shadow collapses on `:active`.

## Light and dark
Tokens on `:root`, redefined under `prefers-color-scheme: dark`, an explicit body background and `color-scheme` set. Scrollbars read the same tokens.
