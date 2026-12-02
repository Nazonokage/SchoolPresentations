# EDP deck visibility and teaching examples

## What changed

All 21 HTML decks retain the approved fundamentals sequence. There are 349 slides, with 14–23 slides per deck. The two longer decks preserve the declaration comparison and the complete M20 assessment instead of reducing text size to fit a shorter outline.

Dark mode is the default even when the operating system prefers light mode. Press L for the optional light theme. Body text is 30px on desktop, code 26px, and labels/controls 24px. Mobile body text is 28px. Ctrl + / - / 0 and Ctrl + wheel adjust text from 70% to 200%, with local persistence.

The explanation slides now pair their concept with one of 86 specific samples. Each deck has two embedded images: a real source excerpt and an actual observed program/browser result. The captures enlarge and restyle the program presentation for teaching. They do not invent results or change the program logic. Each deck has one predict-then-trace demo with default, active, completed and disabled-control states.

The current notes, examples and screenshots use the peso symbol, such as ₱75. This is a currency display label; the programs remain JavaScript or TypeScript. Current source logic is unchanged by that replacement.

## Why it matters

Students can read the explanation alongside a sample and then compare a prediction with a visible result. The larger type, short code examples and internal scrollers support classroom use without shrinking dense content. Keyboard, mouse and touch navigation remain available.

## Supplied guidance used

- [Generic HTML deck prompt](<D:/projects/Skills/generic_deck_prompt_v3.md>): classroom visibility, self-contained decks, navigation, zoom and verification.
- [Lesson slide deck skill](<D:/projects/Skills/lesson-slide-deck.skill>): shell, builder, structure, code controls, trace demos and verifier measurements.
- [PPTX skill](<D:/projects/Skills/frontend/antrophic/skills/pptx/SKILL.md>): applicable layout, typography and visual QA guidance. The requested deliverables remain HTML.
- [Design-first prompting](<D:/projects/Skills/frontend/MengTo/agent-skills/ui/design-first-ui-prompting/SKILL.md>): a single teaching-workspace thesis, system typefaces, one blue accent and consistent spacing.
- [Design audit](<D:/projects/Skills/frontend/MengTo/agent-skills/ui/audit-ai-design-slop/SKILL.md>) and [design quality gate](<D:/projects/Skills/frontend/MengTo/agent-skills/ui/no-ai-design-slop/SKILL.md>): evidence-based correction of sparse explanations, small text, decorative repetition and interaction defects.

## Design audit and corrections

| Evidence | Correction | Effect |
| --- | --- | --- |
| Earlier concept slides displayed a paragraph with substantial unused space and no accompanying sample | Added a specific, copyable sample beside each concept | Connects the explanation to an observable behavior |
| Earlier body/code text was 22px/18px | Increased the type scale and added persistent text zoom | Improves visibility without changing the lesson order |
| Earlier decks used all-caps labels, two accents and a decorative background | Used sentence-case labels, one blue accent and plain surfaces | Gives the code and teaching images a clear hierarchy |
| Original supplied shell reported Copied even when clipboard access failed | Added a truthful manual-copy fallback | Avoids reporting an action that did not succeed |
| A long answer token overflowed the phone layout during testing | Added word wrapping for prose; code/tables/images retain internal scrolling | Prevents page-level horizontal overflow |

## How I verified

The supplied Python verifier could not start because Python Playwright was unavailable. Its text-size, contrast and overflow measurement was reused in a Windows/Node adaptation with the installed Edge/Chromium runtime.

All 349 slides were checked at 1280×720 and 390×800 in dark and optional light modes. The checker covers text size, contrast warnings, horizontal overflow, image labels, code source fidelity, copy-button presence, keyboard navigation, synthetic side buttons, context-menu blocking, help, input shortcut isolation, Ctrl+wheel, remembered zoom and trace-demo completion. Dark defaults are asserted before testing the optional light theme.

All 47 JavaScript samples ran. All nine TypeScript samples passed strict checking, compilation and execution. All 26 complete HTML samples initialized in a fresh document without script errors. Shell setup commands and the configuration example were reviewed; packages were not reinstalled merely to repeat setup. The ten original console/compiled TypeScript examples matched their updated symbol outputs.

See presentations/review/visual-teaching-2026-11-24/checks.json and presentations/visual-build/sample-execution.json for the machine results. Screenshots of titles, concept/code pages, observed program images and activities were inspected. The current ZIP and lab copies are checked against the main deck files after packaging.

## What is not proven

Real projector visibility, Safari/Firefox behavior, physical mouse side buttons, clipboard permissions and screen-reader behavior are not certified. Large code files, tables, enlarged images and 200% text may require scrolling. The optional light theme is provided but is not the default.

## Source issues and formatting

No apparent factual source error was intentionally retained. No source arithmetic or event logic was changed. The original complete-file source keeps its formatting; long lines can scroll. Concept samples are new standalone teaching examples, and their presentation can soft-wrap without changing the copied text. Only the requested currency display changed from the alphabetic label to ₱. No invented quotations, statistics or stock imagery were added.
