---
name: lesson-slide-deck
description: Build a single-file, self-contained HTML slide deck from lesson, module, lecture or training content, with keyboard, mouse and swipe navigation, text zoom, light and dark themes, inline SVG diagrams, copyable code, activities with answer keys, and a real-browser check at the end. Use this whenever the user wants slides, a presentation, a PPT-style or lecture deck delivered as HTML, pastes lesson or module content and asks for a presentation, asks to regenerate, improve or fix such a deck, or mentions their reusable deck prompt. Not for .pptx, .pdf or Google Slides files.
---

# Lesson slide deck

Turn lesson content into one HTML deck per module, check it in a real browser, and report plainly what was and was not proven.

## Workflow

1. **Inputs.** Source content, theme brief, density (light, standard, dense) and mode (default: follow system, light first for projectors). If the source is missing, ask for it. Otherwise ask at most one question; propose a theme in two lines and continue so the user can react.
2. **Read the source.** List its facts, examples, terminology, code, activities, quotes, names and any apparent errors. Keep facts as written. Never invent facts, statistics or quotes. Keep apparent source errors as written and report them at the end.
3. **Theme.** Follow `references/design-rules.md`. Write `theme.css` with light and dark token overrides and exactly one accent. A named theme or skill from the user wins over the defaults.
4. **Outline** 12 to 20 slides, one line each (eyebrow, title, visual), using `references/content-structure.md`.
5. **Write `slides.html`**: only `<section class="s">` blocks, using the components below. Most slides get a visual anchor (inline SVG). If the lesson teaches a behavior, add one small working demo.
6. **Build:** `python scripts/build_deck.py --slides slides.html --theme theme.css --title "…" --out /mnt/user-data/outputs/<name>.html`
7. **Verify (required):** run `python scripts/verify_deck.py --help`, then `python scripts/verify_deck.py <deck> --shots /tmp/shots`. Look at 3 or 4 screenshots (title, code, diagram, activity). Fix every FAIL, then rerun until none remain. Fix or explain each warning.
8. **Deliver** the `.html` file and write the report from `references/verify-and-report.md`.

## Non-negotiables

- Every piece of text is at least 16px, including SVG text and counters. Measure the rendered size; a height cap shrinks an SVG.
- Navigation: right-click, →, Space, PageDown and Mouse5 (button 4) go next; ←, PageUp and Mouse4 (button 3) go back; Home and End; `?` overlay; swipe; progress bar and "n / total". Left-click stays free. Ignore shortcuts while typing. Ctrl +, − and 0 and Ctrl + scroll change text size.
- Eyebrow: small, sentence case, never all caps. Title at least 25px.
- One accent color. Status colors (ok, error, warning) do not count. Colors come from tokens, so light and dark both work.
- Themed scrollbars everywhere content scrolls. Never hide a scrollbar on scrolling content.
- Cards only for genuinely repeated content. No stock photos, invented numbers, testimonials or quotes, emoji icons, decorative motion or gradient washes.
- Sample code is valid, runnable when copied, and has lines of about 56 characters or fewer. If you reformat the source's code to fit, keep the behavior identical and say what you changed.
- One self-contained file. If you write `</script>` inside an example, write `<\/script>`.

## Components in `assets/deck-shell.html`

| Need | Markup |
|---|---|
| Slide | `<section class="s"><div class="eb">Eyebrow</div><h2>Title</h2>…</section>` |
| Columns | `<div class="g2">…</div>`, `<div class="g3">…</div>` (add `mt` for top margin) |
| Panel | `<div class="c">…</div>` (use only for repeated or grouped content) |
| Title slide | `<div class="hero"><div>…</div><svg>…</svg></div>` |
| Code | `<div class="code" data-lang="js|ts|tsx|py|sh|json|none" data-name="file"><pre>escaped code</pre></div>` (adds the Copy button and highlighting) |
| Code beside notes | `<div class="row">` with a `.code` and a `.c` (fixed height, scrolls inside) |
| Diagram | `<svg viewBox="0 0 480 200" role="img"><title>…</title>` with classes `sv-box sv-hl sv-ok sv-bad sv-tx sv-mu sv-line` |
| Predict then trace | `<div class="stepper"><ol><li>…</li></ol></div>` |
| MCQ | `<div class="q2"><div class="c"><b>1. …</b><span class="opts">A. … · B. …</span></div>…</div>` |
| Status colors | `ok`, `bad`, `warn`, `mu` classes |

Detailed design guidance is in `references/design-rules.md`, slide order and activities in `references/content-structure.md`, and the check and report format in `references/verify-and-report.md`.
