# Current EDP basics HTML presentations

All 21 decks match the approved revised sequence. Open [index.html](index.html) to choose a lesson. The decks contain 407 slides. Every module has a topic-matched flow diagram and one to three meme moments placed beside the related discussion. The decks also retain 86 concept-specific samples, 42 real program images and one trace demo per module. Dark mode is the default.

## Topics

M01–M05: running JavaScript, variables and types, operators, control structures, functions/scope, arrays/objects. M06–M08: TypeScript setup and basic types. M09–M17: DOM, listeners, forms, event objects, validation, dynamic lists, cleanup, event flow and timers. M18–M21: small application, review, explanation and solo project.

## Navigation and source

Arrow keys, Space, PageUp/PageDown, Home/End, right-click, mouse side buttons or touch swipe navigate. Ctrl + / - / 0 or Ctrl + wheel changes text size from 70% to 200%, remembered locally. Press ? for shortcuts and L for the optional light/dark switch. Source panels and wide tables scroll. Copy preserves source text; blocked clipboard access shows a manual-copy instruction. Browser printing shows every slide. Instructor answer slides follow quizzes; remove them when preparing quiz-only student copies.

M01 now opens with a JavaScript-platforms meme and a short playable clip. Keep `assets/videos/jsdevbeggar.mp4` beside the HTML decks. To restore the video slide after rebuilding, run `python presentations/add_intro_video.py` from the course root after the visual pass.

## Current build

Run node build-decks.mjs from this folder, or node presentations/build-decks.mjs from the course root. It uses build-visual.mjs, teaching-theme.css, current-course.json, visual-samples.json and the supplied lesson-deck shell and builder. The visual pass then embeds the meme images and lesson-specific diagrams. The older renderers are historical. Each final HTML file embeds its CSS, JavaScript and images.

## Validation

The previous browser checks cover the base lesson decks. The new meme and diagram slides passed structural checks for slide placement, accessible image labels and embedded image data; a fresh rendered browser pass was not available for this update. Physical projectors, mouse buttons, other browsers, clipboard permission and screen readers are not certified.
