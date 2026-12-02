> Superseded by the complete 21-module [current validation](VALIDATION.md). This report records the earlier five-module revision only.

# JavaScript Prelim revision validation

Checked 24 November 2026. Current scope: revised M01–M05 notes, their plain JavaScript examples, the declaration comparison and the post-Prelim TypeScript starter.

| Check | Observed result |
| --- | --- |
| m01.js–m05.js executed with Node 24.18.1 | All five console outputs matched their lesson output blocks |
| M01, M03 and M05 quizzes | Exactly 10 items per quiz; matching answers supplied |
| declarations.js | Reassignment, scope, pre-declaration access, temporal dead zones and const object mutation produced the expected values and labelled errors |
| Optional HTML preview in headless Microsoft Edge | First and second clicks produced totals of ₱65 and click counts 1 and 2 |
| Preview reload and keyboard activation | Reload restored initial text; Enter on the button invoked the listener |
| Browser page errors | None observed |
| TypeScript starter using existing compiler 5.9.3 and Node typings 24.10.0 | Strict project type check passed; compilation succeeded and output matched the guide |
| toggleTask instructor solution | First toggle true, second toggle false, original unchanged, returned object distinct |
| Current lesson/index/guide local links | Checked targets exist |

The first browser launch could not run inside the sandbox. A subsequent approved headless Edge launch completed the checks. The browser check script is instructor/authoring/check-prelim-preview.cjs; its Playwright dependency path is specific to this authoring machine. The student examples do not require Playwright.

The TypeScript guide's fresh npm installation and tsx execution were not run on every lab PC. The compiled route was verified locally using the already installed compiler and typings. The instructor should prepare the packages before the later TypeScript lesson and record the actual lab versions. The supplied information confirms Node is installed on all lab PCs, not that every machine has the same Node version or TypeScript packages.

The previous HTML slide decks, offline-lab, EDP_updated directory and ZIP copies were not regenerated. Their existing validation does not establish that they match the new Prelim notes. M06–M21 retain the earlier event-driven material; only a prerequisite bridge notice was added to M06. This check does not claim new execution coverage for those later lessons.
