# Current ADET instructor answer keys

M00–M05: use [OPENER_ANSWER_KEY.md](OPENER_ANSWER_KEY.md). M06–M21 below match the updated React Native module notes and the continuation decks. Revised 24 November 2026.

## M06 · Lists and shared client state

Add a **hide-completed switch** and a **reset action** (back to the starting two tasks). Show an empty filtered list and the restoration of all rows. Keep the derived-value rule: do not store the filtered list. Use React Native's `Switch`, or a `Button` that toggles a boolean.

Reference behavior: Type `lib` to see Library only. Mark it complete, clear the filter and observe Clinic is unchanged. Add a task, then edit it by pressing its Edit button.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.

## M07 · HTTP, APIs and asynchronous data

1. The server was reached but could not find that resource.
2. No. An HTTP 404 still fulfills the promise; check `response.ok`. Network failures and cancellation can reject it.
3. "Loading…".
4. It is not an array.
5. "No tasks yet"; a successful empty result, not an error.
6. On a phone, `localhost` means the phone itself; use the PC's network address.
7. Reachability: host, port, same network, firewall, binding. Try the phone's browser.
8. On the server only, never in the app or in an `EXPO_PUBLIC_` variable.
9. To see the catch path, which differs from empty and from 404.
10. The old reply overwrites the new one; cancel or tag requests, or disable the button while loading.

## M08 · Persistent CRUD through a database API

Add a **Reopen** action for finished tasks (PATCH `{done: false}`), show a **rejected blank title**, and show that the data **persists after the server is stopped and started** (for the practice server, note what that proves and what it does not). Use the practice server, or one real backend if your lab has one.

Reference behavior: Add Library, finish it, press Refresh and see its check mark. Delete it and refresh to see it disappear. A blank title shows `HTTP 422`. Stop the practice server and every action shows a network error, with the old list still on screen.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.

## M09 · Local storage and offline behavior

1. Unsent text, such as a half-written request.
2. A stored copy of data for speed or offline reading; not the source of truth.
3. Structured records that need queries.
4. `null`; the sample shows "Nothing saved yet" and uses an empty string.
5. The value stored under the key.
6. It replaces the unsaved text with the stored value.
7. It is stored on that installation only.
8. Pending edits also need operation IDs, retry rules and a conflict policy.
9. Secure storage (M11).
10. Compare a base revision or last-updated value before applying the edit.

## M10 · Server state and reliable mutations

Add a **Retry (refetch) button** that appears when loading failed, and show **recovery after the practice server is started again**. Do not repeat the POST automatically. Use `count.refetch()`.

Reference behavior: The count rises after Add visit and the refetch. With the practice server stopped, Add shows "Save failed" and the count itself does not change, because nothing asked for a new read. A failed refetch (the Retry button in the activity) shows "Cannot load" with the last known count.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.

## M11 · Authentication, authorization and secure sessions

1. Proving who the user is.
2. Deciding what that user may access.
3. Small secrets such as session material.
4. `ana`.
5. No; authorization (ownership).
6. The locally stored actor value.
7. The client is under the user's control; the server must enforce the rule.
8. No; expiry and revocation are server policy.
9. The backend, on every request.
10. The `state` value and the response, then validate tokens on the server; PKCE for mobile public clients.

## M12 · Hardware, permissions and attachments

Add a **cancellation message** ("No photo taken") and a **text-only report path**: a text box for the problem description and a Submit button that works with or without a photo and shows a summary line. Demonstrate all three camera outcomes.

Reference behavior: Allow attaches a photo. Remove clears it. Deny shows the fallback message. Cancel changes nothing.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.

## M13 · Notifications and background work

1. A reminder the device schedules and shows without a server.
2. A backend sender, a push service and a device token.
3. The operating system.
4. 10 seconds.
5. "Reminders disabled".
6. Only that the request was accepted, not that it was shown.
7. A foreground notification needs a handler that allows showing it.
8. The OS applies battery, network and other constraints.
9. A clear message and an alternative such as an in-app reminder list.
10. BackgroundTask / TaskManager (deferrable work), not an exact alarm.

## M14 · Linking, sharing and location

Share **your selected campus place** and add a **visible address fallback** on the screen that stays readable if the hand-off fails or is cancelled. Show one normal result and one cancel or failure.

Reference behavior: Share shows a chooser. Open map hands off a link to an Iloilo location. Return shows the feedback message. Opening a web link needs a handler and may need internet on the phone.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.

## M15 · Audio, video and app performance

1. Loading, playing, pausing and rewinding one audio source.
2. It works offline and needs no network.
3. Moves playback to the start.
4. Starts playing from the start.
5. "playing".
6. Suspend playback and keep the position.
7. Silent mode, volume, audio focus and output route.
8. Development mode adds extra checks; measure a release build.
9. Measure before and after on the same device and build.
10. Add a visible status and a transcript or captions.

## M16 · Backend alternatives and emerging technologies

Change the **server rule** so that, when the task list is empty, the tip is different (for example "Add one small task first."). In the practice server, read `practiceTasks.length`. Show the tip for an empty list, the tip for a non-empty list, and your offline fallback. Explain why a private provider key would stay on the server.

Reference behavior: With the practice server on, the message starts with "Server:". Stop it and the next press uses "Offline:". Add sample task puts a record on the practice server, which the activity needs.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.

## M17 · Testing, security and release planning

1. A test at the edge of a rule, such as the exact limit.
2. A build believed ready to ship, pending the final checks.
3. To decide which JavaScript updates are compatible with which native build.
4. No; it trims to empty.
5. Yes.
6. No; it is over 80.
7. Native code is inside the installed binary, which a JS update cannot change.
8. It is bundled into the app and readable by anyone.
9. A release rehearsal, tests, and a review of store rules and privacy disclosures.
10. When a native dependency, permission or runtime version changes.

## M18 · Solo project integration

Implement **your own domain feature** on top of this checkpoint (for example a priority flag, a due text or a category). Submit a short diagram, the change, the run commands, a persistent result and failure evidence, and one acceptance criterion you tested.

Reference behavior: A personal errand appears after creating and refreshing. A failed request shows feedback and the existing screen remains usable.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.

## M19 · Finals rehearsal and repair

1. On the component's event prop, such as `onPress`.
2. Leading and trailing whitespace.
3. Runtime validation where data enters (client reply check and server); not TypeScript.
4. Rejected.
5. Accepted.
6. The spaces become truthy text, so it is Accepted, which is the bug.
7. It runs on every render and can trigger repeated updates.
8. The persistence layer: storage, API or database, not the label.
9. Same input before and after, plus an explanation of the changed line.
10. One core flow that works, with a success path and a failure path.

## M20 · Applied knowledge for the mini-capstone defense

1. State, such as `useState` (M02, M03).
2. In each card's own component state (M04).
3. The record's stable ID, not its row position (M06).
4. The stable record ID in the route (M05).
5. The PC's network address or a reachable host name; `localhost` is the phone itself (M07).
6. An HTTP error response can still fulfill `fetch`; check `response.ok`. Network failures and cancellation can reject it (M07).
7. Runtime validation of the response shape (M07, M19).
8. An empty state such as "No tasks yet", not an error (M07).
9. Reload before retrying; use a client-made operation ID so the server can ignore a repeat (M08, M09, M10).
10. In the server's environment, never in the app (M07, M08).
11. Both servers follow one API contract and return the same JSON; only the base URL differs (M08).
12. Restart the app and reload from the API, or open a second client (M08).
13. Invalidate the query key and refetch (M10).
14. Local key/value storage (M09).
15. The server/backend (M11).
16. A text-only path that does not need the photo (M12).
17. Seeing the notification on the device after backgrounding, or a recorded response when tapped (M13).
18. A development build (M12, M13, M17).
19. Let the text wrap, remove fixed heights, allow scrolling and test with larger fonts (M04).
20. 80 characters accepted and 81 characters rejected (M17).

Allow about 15 minutes per essay. Write one or two focused paragraphs each, using your proposed project where possible.

1. Choose one campus problem and defend your mobile design. Trace a tap from the screen through validation and the API to a SQL row or MongoDB document, then back to the UI. Justify your chosen storage and name one decision you could change without changing the API contract.
2. Your demo phone loses its connection immediately after Save. Explain what the app knows, what the student sees, and how to recover without silently duplicating a record. Describe a reproducible test and the evidence you would show the panel.

**Essay rubric (5 points each).**

| Criterion | Points |
|---|---:|
| Correct trace or recovery steps in order, with the layer named | 2 |
| Justified choice and what could change without breaking the contract | 1 |
| A reproducible test and the evidence shown | 1 |
| Clear, specific writing tied to a real project | 1 |

Suggested score: quiz 20 points plus 5 per essay, 30 total. Keep both essays as rehearsal notes for [Module 21](ADET_M21.md). The summative and periodical have separate slots.

### Instructor notes

Pacing: 5 introduction, 20 quiz, 30 essays, 5 wrap-up. Accept any answer that names the idea in the key. Essay 2 should mention that the app cannot know whether the server saved the record, so it reloads or checks before retrying. Device behavior is not recorded for this module.

## M21 · Mini-capstone announcement and solo project readiness

Submit your personal runnable project, a five-minute demo and a recorded clean-start check. Include one repaired or gracefully handled failure. Your instructor gives the rubric for the actual solo mini-capstone separately.

Reference behavior: Tapping each item advances the count to 5/5. Tapping an item again unchecks it. The count records your rehearsal, not automated proof.

Use the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.
