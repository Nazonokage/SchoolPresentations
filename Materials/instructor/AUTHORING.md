# Current EDP course authoring

The approved 21-module basics sequence is authored by instructor/authoring/revise-course-basics.py. It preserves the five revised Prelim notes, writes M06–M21 and the current contents, guides and example source, and generates current-course.json. Run the compiler for examples/basics, then presentations/build-decks.mjs. Finally run package-current-course.py after validation to refresh distribution copies.

Do not run update-prelims-2026-11-24.py or the older architecture-course authoring scripts for this sequence. They are historical. The current visual deck build uses build-visual.mjs, teaching-theme.css, visual-samples.json and the supplied lesson-deck shell. Current HTML validation uses verify-visual-course.cjs; its Playwright installation path belongs to this authoring machine. Student examples have no Playwright dependency.

After any content change, check the matching module notes, deck, answers and examples together. Preserve the user's approved topic order and Prelim assessment boundaries.
