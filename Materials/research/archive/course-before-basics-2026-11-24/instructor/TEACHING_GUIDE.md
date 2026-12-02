# EDP instructor teaching guide

## Current Prelim scope

Revised 24 November 2026. Teach M01 running JavaScript and types, M02 operators, M03 control structures, M04 functions and scope, and M05 arrays and objects. Use examples/prelims; no npm packages, server or TypeScript compiler are required. A browser console is enough, with Node as an optional second execution route.

Use 60–90 minutes per prepared lesson, adjusting to the timetable. First ask students to predict output, then run, explain and modify. If they struggle, repeat a smaller program before introducing another abstraction. Give functions and scope a full lesson rather than compressing all syntax into Day 1.

Odd Prelim lessons have one 10-item quiz, even lessons one coding activity. The answer key now matches those revised lessons. Guided practice is ungraded. M05's DOM/listener preview and four event terms are orientation only and are excluded from the Prelim quiz. Summative and periodical exams need separate slots and papers.

## Event-driven progression after Prelims

Follow the bridge in the compiled contents: familiar JavaScript, TypeScript inference and annotations, typed functions and object shapes, compile/check/run, then DOM events and event objects. Reintroduce event-loop mechanics, async work and Node events using the archived old M02–M05 material as appropriate. Do not jump directly from arrays into the existing typed event bus in M06.

The later M06–M21 lessons retain their old authored content, assessment scheme and finals sequence. Their prerequisites and readiness must be checked against the revised Prelims. Advanced topics are later references until the post-Prelim teaching sequence is prepared. Preserve M19 rehearsal, M20 defense preparation and M21 project readiness.

## Material status

Current Prelim sources are modules/EDP_M01.md through EDP_M05.md and examples/prelims. Older HTML decks, bundled copies, ZIP files, visual guides and offline-lab still reflect the previous sequence. Do not present their old Prelim questions as this unit's assessment. Historical validation reports describe the previous examples only; see PRELIM_VALIDATION.md for current checks.

Before distributing material, use the current module index and answer key together. The earlier guide is preserved under research/archive/prelims-before-2026-11-24. No claim of newly tested TypeScript or advanced examples follows from the Prelim revision.

## Computer lab and TypeScript bridge

All computer-lab PCs already have Node.js installed. Use `node` as the main Prelim execution route, and a browser for the HTML/DOM preview. TypeScript packages still need separate preparation.

[TypeScript starter guide for after Prelims](../modules/TYPESCRIPT_STARTER_GUIDE.md) covers setup, inference, types, tuples, interfaces, typed functions, narrowing, checking, compiling and the toggleTask challenge.
