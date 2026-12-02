# Verify and report

## Verify (required)
Run `scripts/verify_deck.py <deck> --shots /tmp/shots`. It opens the deck in headless Chromium at 1280x720 (light and dark) and 390x800, then reports FAIL, warn and note lines. A deck passes only with zero FAIL lines.

It checks: console errors; every text node (including SVG text) at least 16px; no horizontal overflow; arrow, Space, PageUp, PageDown, Home and End; Mouse4, Mouse5 and context-menu handling (synthetic events); Ctrl zoom; exactly one visible slide with the others `aria-hidden`; shortcuts ignored while typing; sentence-case eyebrows; themed scrollbar CSS; dark differing from light; Copy buttons on code cards. Warnings cover low contrast, unnamed SVG or images, missing headings and external resources.

After it passes, open three or four screenshots and look for what a script cannot judge: crowding, a weak focal point, a diagram that does not show the concept.

## Cannot be tested here
A real projector, Safari or Firefox, physical mouse side buttons, clipboard permission, and screen readers. Say so in the report.

## Report (plain language, short sentences)
Lead with the answer and the file name, then:

- **What changed:** slide count, theme, notable decisions.
- **Why it matters:** one line on the choices that affect the audience.
- **How I verified:** the checks that ran and their result.
- **What is not proven:** the untested items above, plus any warnings left and why.
- **Source issues:** apparent errors kept as written, anything reformatted (code lines), assumptions you made.

Do not write "everything works" unless every part was tested. Say "the checked parts work". Separate fact from judgment.
