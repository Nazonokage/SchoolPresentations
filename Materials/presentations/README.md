# ADET React Native HTML presentations

Open [index.html](index.html) for all 22 decks, M00–M21. Lesson content is retained across the six opening modules and the 16-deck continuation. The complete set now contains 483 slides, with one topic flow diagram and one to three related meme moments in every module.

The decks keep ADET's dark purple palette and use large scalable text, source images, concept/code explanations, editable trace tables, complete App.tsx panels and current assessments. Meme images sit beside related concepts; flow diagrams trace the lesson processes. Source images are actual code/document excerpts; expected flows are labeled lesson models. No image is claimed as a recorded phone result. Meme source files are stored in this subject's own `assets/memes` directory, separate from EDP.

M00 now introduces why JavaScript is useful for React Native and includes a playable meme clip. Keep `assets/videos/jsdevbeggar.mp4` beside the HTML decks. The shared video slide can be restored after a rebuild by running `python ../EDP/presentations/add_intro_video.py` from this course root.

Arrow keys, Space, PageUp/PageDown, Home/End, right-click, side buttons and swipe navigate the new decks. Ctrl + / - / 0 and Ctrl + wheel scale text from 70% to 200%. Press ? for help; L toggles an optional light theme. Existing opener navigation is preserved.

## Rebuild the continuation

1. Run `python presentations/prepare_continuation.py` from the course root after reviewing module changes. This synchronizes M06–M21 examples and keys from the notes, preserving older versions.
2. Run `node presentations/capture_continuation.cjs` to refresh source images using the author's installed browser tooling.
3. Run `python presentations/build_continuation.py` to generate M06–M21 and update the complete index/manifest. The visual helper refreshes the embedded meme images and diagrams in all 22 decks.
4. Run `node presentations/check_continuation.cjs`, the strict checkpoint checker and the practice-model checks. The browser tool path belongs to the authoring machine, not the student runtime.

The local deck runtime is copied under instructor/continuation-2026-11-24/deck-runtime. The builder can use it if EDP is not beside this course. Do not run the old generic authoring build.py over the updated notes. M00–M05 content and optional Router setup are maintained separately.

Instructor answers appear near the end of quiz decks. Remove them before distributing a quiz-only copy. Native phone/emulator, permission, hardware and lab-network behavior still needs actual testing; see [validation](../instructor/CONTINUATION_VALIDATION.md).
