# Current React Native example setup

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
