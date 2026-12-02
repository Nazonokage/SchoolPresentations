"""Maintain entry points and current status after the continuation checks."""
from pathlib import Path
import json,re,shutil,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'instructor/continuation-2026-11-24'
def backup(p):
    d=OUT/'previous'/p.relative_to(ROOT)
    if p.exists() and not d.exists():d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d)
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s.strip()+'\n',encoding='utf-8')
manifest=json.loads((ROOT/'presentations/deck-manifest.json').read_text(encoding='utf-8'))
checks=json.loads((OUT/'browser/checks.json').read_text(encoding='utf-8'))
types=json.loads((OUT/'typecheck.json').read_text(encoding='utf-8'))
models=json.loads((OUT/'practice-model-checks.json').read_text(encoding='utf-8'))
assert len(manifest)==22 and checks['passed'] and types['exitCode']==0 and models['passed']
for name,h in json.loads((OUT/'opener-preservation.json').read_text(encoding='utf-8')).items():assert hashlib.sha256((ROOT/'presentations'/name).read_bytes()).hexdigest()==h

p=ROOT/'README.md';backup(p);s=p.read_text(encoding='utf-8')
s=s.replace('HTML decks currently cover M00–M05; physical phone/emulator validation remains outstanding.','HTML decks now cover all 22 lessons, M00–M21. The M06–M21 continuation uses the updated React Native + Expo + TypeScript notes and synchronized examples. Physical phone/emulator validation remains outstanding.')
s+='\n## Completed presentation continuation — 24 November 2026\n\n[Open all 22 HTML decks](presentations/index.html) · [Continuation validation](instructor/CONTINUATION_VALIDATION.md). The opening-module lesson content is retained. Every module includes a lesson flow diagram and one or two related meme image moments. M20 is written defense preparation; the runnable readiness checklist is M21.\n';write(p,s)

p=ROOT/'examples/README.md';backup(p)
write(p,'''# Current React Native example setup

Use the updated module index and M00–M21 notes. These are React Native + Expo + TypeScript examples, not browser React or HTML applications. M00 is paper-only. M01–M19 and M21 have executable App.tsx checkpoints. M20 is the 20-item written quiz and two essays; its former checklist was archived, and M21 is the current readiness checklist.

## Student workflow

Make a separate student copy of the prepared M01/offline starter, then copy the chosen lesson's complete App.tsx into that copy. Run `npx tsc --noEmit`, then `npx expo start --offline` in the prepared lab or `npx expo start` online. Metro transpiles and does not replace type checking. Do not overwrite another student's work.

The course baseline is Expo SDK 58, React Native 0.88.1 and TypeScript 6.0.3. The supplied manifest/lockfile controls exact preparation. The official Expo reference still identifies SDK 58, and React Native's stable documentation is 0.88, checked 24 November 2026. [Expo reference](https://docs.expo.dev/versions/latest/) · [React Native versions](https://reactnative.dev/versions).

All lab PCs have Node.js, but native display still needs a compatible phone client or prepared emulator and a successful lab smoke test. Prepare packages before class. A working browser presentation or TypeScript check is not a phone test.

## Packages and practice models

M06 needs no extra package. M07, M08, M16 and M18 contain an in-app practice server and can rehearse failure without a real API. M10 uses the same practice-server route but requires @tanstack/react-query pre-installed. M12's core camera is a labeled practice model; the real-camera CameraExtension.tsx is optional and needs expo-image-picker and a supported device.

M09 uses AsyncStorage, M11 uses SecureStore, M13 uses notifications and M15 uses audio. Follow each module's Install first block and use `npx expo install` for Expo-compatible packages. Copy M15/tone.wav beside its App.tsx. Use the real [API examples](api/README.md) only after separately preparing and checking that route.

## Instructor tools

`node select.mjs 01` through `19`, or `21`, is an instructor convenience that replaces mobile/App.tsx. Save changes before selecting. Do not select M20. The broader examples/mobile project is not the template-only student starter.

From examples/mobile, `node check-all.mjs` checks current core checkpoints and the M12 camera extension with the course TypeScript compiler from the prepared starter. It does not change mobile/App.tsx. The separate M05 Router extension has its own configuration and native validation requirements.

M06–M21 example files now match the current module code blocks. Older versions are preserved under instructor/continuation-2026-11-24/previous. Do not upload dependency folders, caches or private environment files as student submissions.
''')

p=ROOT/'instructor/TEACHING_GUIDE.md';backup(p);s=p.read_text(encoding='utf-8')
s=s.replace('M06–M21 keys remain in ANSWER_KEY.md until those batches are rewritten.','M06–M21 keys in ANSWER_KEY.md now match the updated notes and completed continuation decks.')
s=s.replace('Every coding module offers one graded activity in three equal-point modes; never grade all three.','Regular coding modules offer one graded activity in three equal-point modes; never grade all three. A substitute for the whole M21 capstone is a separate instructor decision.')
s=s.replace('Pre-seed a private practice dataset and verify phone-to-PC reachability before M07.','Start with the in-app practice-server route in M07. Before using a real API, prepare its dataset and verify phone-to-PC reachability separately.')
s+='\n## Current continuation\n\nThe 16 M06–M21 decks are complete and indexed in presentations/index.html. Use the updated module notes and synchronized source files. M20 remains written assessment; M21 now has its own executable checklist. Use CONTINUATION_VALIDATION.md for current measured scope, and announce each next coding module’s laptop preparation at the end of its preceding meeting.\n';write(p,s)

p=ROOT/'modules/README.md';backup(p);s=p.read_text(encoding='utf-8')
s+='\n## HTML presentation continuation\n\n[All 22 decks, M00–M21](../presentations/index.html) are now available. M06–M21 use the updated notes and synchronized examples, with current quiz keys and coding modes. See [continuation validation](../instructor/CONTINUATION_VALIDATION.md) for strict type checks, practice-model tests, browser checks and untested native behavior.\n';write(p,s)

write(ROOT/'presentations/README.md',f'''# ADET React Native HTML presentations

Open [index.html](index.html) for all 22 decks, M00–M21. All 22 module decks receive one topic flow diagram and one or two related meme images. The 16-deck continuation uses the updated React Native + Expo + TypeScript module notes, not the older compiled outline.

The continuation keeps ADET's dark purple palette and adds large scalable text, source images, concept/code explanations, editable trace tables, complete App.tsx panels and current assessments. Source images are actual code/document excerpts; expected flows are labeled lesson models. No image is claimed as a recorded phone result.

Arrow keys, Space, PageUp/PageDown, Home/End, right-click, side buttons and swipe navigate the new decks. Ctrl + / - / 0 and Ctrl + wheel scale text from 70% to 200%. Press ? for help; L toggles an optional light theme. Existing opener navigation is preserved.

## Rebuild the continuation

1. Run `python presentations/prepare_continuation.py` from the course root after reviewing module changes. This synchronizes M06–M21 examples and keys from the notes, preserving older versions.
2. Run `node presentations/capture_continuation.cjs` to refresh source images using the author's installed browser tooling.
3. Run `python presentations/build_continuation.py` to generate only M06–M21 and update the complete index/manifest.
4. Run `node presentations/check_continuation.cjs`, the strict checkpoint checker and the practice-model checks. The browser tool path belongs to the authoring machine, not the student runtime.

The local deck runtime is copied under instructor/continuation-2026-11-24/deck-runtime. The builder can use it if EDP is not beside this course. Do not run the old generic authoring build.py over the updated notes. M00–M05 content and optional Router setup are maintained separately.

Instructor answers appear near the end of quiz decks. Remove them before distributing a quiz-only copy. Native phone/emulator, permission, hardware and lab-network behavior still needs actual testing; see [validation](../instructor/CONTINUATION_VALIDATION.md).
''')

write(ROOT/'instructor/CONTINUATION_VALIDATION.md',f'''# ADET continuation validation — 24 November 2026

## Completed scope

All 16 missing HTML decks, M06–M21, are authored from the current React Native lesson notes. There are now 22 indexed decks, M00–M21. The new decks contain {sum(d['slides'] for d in manifest if d['module']>=6)} slides. The M00–M05 lesson text is retained while their presentation visuals are refreshed.

The 15 current App.tsx checkpoints across M06–M19/M21 and the optional M12 CameraExtension.tsx were synchronized from the notes. Old files were preserved. M21's missing example was created. The instructor answer key now matches the actual module questions. M20 remains written defense preparation; its old checklist was archived and the selector now uses M21.

## Checks passed

- Strict TypeScript checking of all 16 continuation TSX files using the installed TypeScript 6.0.3 compiler with the course Expo SDK 58 / React Native 0.88.1 type environment.
- The maintained examples/mobile/check-all.mjs also passed for M01–M19, M21 and the M12 camera extension, without changing the selected student App.tsx. The separate M05 Router project was not included in that fresh check.
- The five in-app practice-server models passed empty-list, blank-input rejection, create/read/update/delete, missing-record, server-down and recovery tests. M16's tip shape and M17's 80/81-character boundary were checked.
- All {sum(d['slides'] for d in manifest if d['module']>=6)} new slides opened in headless Edge at 1280×720 and 390×800, in dark and optional light modes, with no script errors, text below 16px, contrast warnings or slide-level horizontal overflow. Source panels, code excerpts, tables and enlarged images scroll internally where needed.
- Quiz item counts, complete source fidelity, copy-button presence, keyboard navigation, input shortcut isolation, help, synthetic side-button blocking and persistent 70%–200% text zoom passed.
- The six preserved opener decks opened successfully. Their complete typography/interaction systems were not newly certified by the continuation test.

Evidence: continuation-2026-11-24/typecheck.json, practice-model-checks.json, browser/checks.json, source-sync.json and opener-preservation.json. Representative title, concept/code, trace and assessment screenshots were visually inspected. Explanation excerpts may add whitespace for readable chaining; complete-file source is unchanged by that display formatting.

## Current documentation and source correction

The official [Expo reference](https://docs.expo.dev/versions/latest/) identifies SDK 58, and [React Native's versions page](https://reactnative.dev/versions) identifies 0.88 as the current stable documentation line, checked on 24 November 2026. The course retains its pinned installed patch baseline; no dependency upgrade was performed merely to build slides. [React list keys](https://react.dev/learn/rendering-lists) and [FlatList](https://reactnative.dev/docs/flatlist) support the list-identity teaching points.

M07 and M20 were corrected to avoid saying fetch rejects only on network failure. An HTTP error response can fulfill the promise, while cancellation and request failures can reject it. See [MDN Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch). The corrected notes and quiz keys are used by the decks.

## Outstanding native checks

No physical-phone or emulator execution is claimed. Actual Expo Go compatibility, notification delivery, camera permission/results, audio playback, sharing/linking, real APIs/databases and classroom LAN behavior still require a smoke test. Type checking and practice-model tests do not establish those results. Clipboard permissions, physical mouse buttons, screen readers and other browsers are not certified.

The simple practice server and camera are labeled teaching models. They are not durable services or real permission/camera tests. M10's query package must be prepared before the lab or the written alternative used. M21's whole-project substitute remains an instructor decision.
''')

p=ROOT/'instructor/VALIDATION.md';backup(p)
write(p,'''# Current ADET validation entry point

Use [CONTINUATION_VALIDATION.md](CONTINUATION_VALIDATION.md) for the completed M06–M21 presentation and source synchronization, checked 24 November 2026. It separates strict checks and practice-model/browser tests from outstanding native-device behavior.

The earlier validation report is preserved under continuation-2026-11-24/previous/instructor/VALIDATION.md. Its earlier bundling and database results are historical evidence, not a claim that the newly synchronized native screens were run on a phone.
''')

subjects=ROOT.parent/'README.md';s=subjects.read_text(encoding='utf-8')
s=s.replace('22 authored notes; six opener decks; phone/emulator validation outstanding','22 authored notes and 22 indexed decks; React Native continuation complete; phone/emulator validation outstanding')
write(subjects,s)
promotion=ROOT.parents[1]/'Organization/Subject_Promotion_2026-11-24/README.md'
if promotion.exists():
    s=promotion.read_text(encoding='utf-8')
    s+='\n## Subsequent ADET continuation\n\nAfter the relocation inventory, the 16 missing ADET decks were completed. The current course now has 22 indexed decks. The six-deck count above records the relocation state. See Subjects/ADET/instructor/CONTINUATION_VALIDATION.md for current checks and limits.\n';write(promotion,s)

print(json.dumps({'total_decks':22,'new_decks':16,'new_slides':sum(d['slides'] for d in manifest if d['module']>=6),'current_docs_and_subject_index':'updated'}))
