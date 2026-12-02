# ADET continuation validation — 24 November 2026

## Completed scope

All 16 missing HTML decks, M06–M21, are authored from the current React Native lesson notes. There are now 22 indexed decks, M00–M21. The new decks contain 309 slides. SHA-256 comparison confirms the six M00–M05 opener files are unchanged.

The 15 current App.tsx checkpoints across M06–M19/M21 and the optional M12 CameraExtension.tsx were synchronized from the notes. Old files were preserved. M21's missing example was created. The instructor answer key now matches the actual module questions. M20 remains written defense preparation; its old checklist was archived and the selector now uses M21.

## Checks passed

- Strict TypeScript checking of all 16 continuation TSX files using the installed TypeScript 6.0.3 compiler with the course Expo SDK 58 / React Native 0.88.1 type environment.
- The maintained examples/mobile/check-all.mjs also passed for M01–M19, M21 and the M12 camera extension, without changing the selected student App.tsx. The separate M05 Router project was not included in that fresh check.
- The five in-app practice-server models passed empty-list, blank-input rejection, create/read/update/delete, missing-record, server-down and recovery tests. M16's tip shape and M17's 80/81-character boundary were checked.
- All 309 new slides opened in headless Edge at 1280×720 and 390×800, in dark and optional light modes, with no script errors, text below 16px, contrast warnings or slide-level horizontal overflow. Source panels, code excerpts, tables and enlarged images scroll internally where needed.
- Quiz item counts, complete source fidelity, copy-button presence, keyboard navigation, input shortcut isolation, help, synthetic side-button blocking and persistent 70%–200% text zoom passed.
- The six preserved opener decks opened successfully. Their complete typography/interaction systems were not newly certified by the continuation test.

Evidence: continuation-2026-11-24/typecheck.json, practice-model-checks.json, browser/checks.json, source-sync.json and opener-preservation.json. Representative title, concept/code, trace and assessment screenshots were visually inspected. Explanation excerpts may add whitespace for readable chaining; complete-file source is unchanged by that display formatting.

## Current documentation and source correction

The official [Expo reference](https://docs.expo.dev/versions/latest/) identifies SDK 58, and [React Native's versions page](https://reactnative.dev/versions) identifies 0.88 as the current stable documentation line, checked on 24 November 2026. The course retains its pinned installed patch baseline; no dependency upgrade was performed merely to build slides. [React list keys](https://react.dev/learn/rendering-lists) and [FlatList](https://reactnative.dev/docs/flatlist) support the list-identity teaching points.

M07 and M20 were corrected to avoid saying fetch rejects only on network failure. An HTTP error response can fulfill the promise, while cancellation and request failures can reject it. See [MDN Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch). The corrected notes and quiz keys are used by the decks.

## Outstanding native checks

No physical-phone or emulator execution is claimed. Actual Expo Go compatibility, notification delivery, camera permission/results, audio playback, sharing/linking, real APIs/databases and classroom LAN behavior still require a smoke test. Type checking and practice-model tests do not establish those results. Clipboard permissions, physical mouse buttons, screen readers and other browsers are not certified.

The simple practice server and camera are labeled teaching models. They are not durable services or real permission/camera tests. M10's query package must be prepared before the lab or the written alternative used. M21's whole-project substitute remains an instructor decision.
