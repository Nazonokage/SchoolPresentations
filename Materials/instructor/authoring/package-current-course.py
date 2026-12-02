"""Refresh course entry points, the distribution ZIP, and the lab's current copy."""
from pathlib import Path
import shutil,json,zipfile,re,hashlib
ROOT=Path(__file__).resolve().parents[2]
ARCHIVE=ROOT/'research/archive/course-before-basics-2026-11-24'
visual=(ROOT/'presentations/review/visual-teaching-2026-11-24/checks.json').exists()
manifest=json.loads((ROOT/'presentations/deck-manifest.json').read_text(encoding='utf-8'))
slide_count=sum(x['slides'] for x in manifest)
def write(rel,text):
    p=ROOT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.strip()+'\n',encoding='utf-8')
def local(p):
    p.resolve().relative_to(ROOT.resolve())
    return p

write('examples/README.md','''# Current EDP example entry points

The current course follows JavaScript basics, TypeScript basics and small browser event programs. All lab PCs have Node.js.

- M01–M05: [prelims/README.md](prelims/README.md). Run the plain .js files using node.
- M06–M08: [basics/README.md](basics/README.md). Prepare TypeScript, type-check, compile and run.
- M09–M16, M18, M20, M21: open the matching HTML file in basics. Keep its JavaScript companion beside it.
- M17 and M19: run node basics/m17.js or node basics/m19.js.
- [Detailed TypeScript starter guide](../modules/TYPESCRIPT_STARTER_GUIDE.md).

Older m01.mjs–m20.mjs files in this parent folder are historical examples from the previous course. They are outside the current module sequence. No RxJS, broker, database or server setup is required for the current basics lessons. Use the current subfolders or refreshed distribution ZIP.
''')

write('presentations/README.md',f'''# Current EDP basics HTML presentations

All 21 decks match the approved revised sequence. Open [index.html](index.html) to choose a lesson. The decks contain {slide_count} slides. The visual teaching revision uses the supplied lesson-deck skill, larger scalable type, 86 concept-specific samples, 42 real program images and one trace demo per module. Dark mode is the default, as requested.

## Topics

M01–M05: running JavaScript, variables and types, operators, control structures, functions/scope, arrays/objects. M06–M08: TypeScript setup and basic types. M09–M17: DOM, listeners, forms, event objects, validation, dynamic lists, cleanup, event flow and timers. M18–M21: small application, review, explanation and solo project.

## Navigation and source

Arrow keys, Space, PageUp/PageDown, Home/End, right-click, mouse side buttons or touch swipe navigate. Ctrl + / - / 0 or Ctrl + wheel changes text size from 70% to 200%, remembered locally. Press ? for shortcuts and L for the optional light/dark switch. Source panels and wide tables scroll. Copy preserves source text; blocked clipboard access shows a manual-copy instruction. Browser printing shows every slide. Instructor answer slides follow quizzes; remove them when preparing quiz-only student copies.

## Current build

Run node build-decks.mjs from this folder, or node presentations/build-decks.mjs from the course root. It uses build-visual.mjs, teaching-theme.css, current-course.json, visual-samples.json and the supplied lesson-deck shell and builder. The older renderers are historical. Each final HTML file embeds its CSS, JavaScript and images.

## Validation

Every slide was checked in headless Microsoft Edge at 1280×720 and 390×800 in dark and optional light modes. Checks cover readable text, navigation, zoom limits, source fidelity, image labels, script errors and horizontal overflow. See review/visual-teaching-2026-11-24/checks.json and instructor/DECK_VISIBILITY_REPORT.md. Physical projectors, mouse buttons, other browsers, clipboard permission and screen readers are not certified.
''')
write('presentations/redesign.mjs',"// Compatibility entry point: current visual teaching renderer.\nawait import('./build-visual.mjs');")

p=ROOT/'modules/TYPESCRIPT_STARTER_GUIDE.md'
t=p.read_text(encoding='utf-8').replace('Use this bridge after the five JavaScript fundamentals lessons and before the existing typed-event lesson.', 'Use this guide alongside M06–M08, after the five JavaScript fundamentals lessons and before the DOM/event unit.')
write('modules/TYPESCRIPT_STARTER_GUIDE.md',t)
write('modules/QUICK_REFERENCE.md','''# EDP basics quick reference

[Module index](README.md) · [TypeScript starter guide](TYPESCRIPT_STARTER_GUIDE.md)

| Term | Meaning |
| --- | --- |
| var | Function-scoped declaration in a function; recognizes older code |
| let | Block-scoped binding that can be reassigned |
| const | Block-scoped binding that cannot be reassigned; its object/array contents may still change |
| typeof | Inspects a value's type, with historical quirks such as typeof null returning object |
| Parameter / argument | Name in the function definition / value supplied by a call |
| Return value | Result supplied to a function's caller |
| Scope | Region where a name can be accessed |
| Array | Ordered collection with zero-based indexes |
| Object | Collection of named properties |
| TypeScript | JavaScript with static descriptions and checks of expected types |
| Type inference | Deducing a type from context or an initial value |
| Union / narrowing | Allowed alternative types / reducing those alternatives through a check |
| DOM | Browser representation of document elements |
| Event | Signal dispatched when something happens, such as click, load or keydown |
| Event listener | Function registered to react to a specified event |
| Event object | Details about the occurrence; properties depend on event type |
| target / currentTarget | Originating element / element whose listener is currently executing |
| Event loop | Host coordination of queued work after current synchronous work; microtasks and rendering also affect scheduling |
| preventDefault | Cancels a cancelable default action |
| Bubbling | An event propagating from the target through ancestors when supported |
| Delegation | Using a parent listener to handle relevant child interactions |
| State / render | Stored application data / displaying that data |
| Timer handle | Reference used to cancel a pending timeout or interval |

JavaScript supports event-driven programs, while ordinary statements execute sequentially. A registered callback is a function reference. Callbacks are not automatically asynchronous, and script-dispatched DOM events can run synchronously.

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [DOM listeners](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) · [Execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
''')
write('instructor/AUTHORING.md','''# Current EDP course authoring

The approved 21-module basics sequence is authored by instructor/authoring/revise-course-basics.py. It preserves the five revised Prelim notes, writes M06–M21 and the current contents, guides and example source, and generates current-course.json. Run the compiler for examples/basics, then presentations/build-decks.mjs. Finally run package-current-course.py after validation to refresh distribution copies.

Do not run update-prelims-2026-11-24.py or the older architecture-course authoring scripts for this sequence. They are historical. The current visual deck build uses build-visual.mjs, teaching-theme.css, visual-samples.json and the supplied lesson-deck shell. Current HTML validation uses verify-visual-course.cjs; its Playwright installation path belongs to this authoring machine. Student examples have no Playwright dependency.

After any content change, check the matching module notes, deck, answers and examples together. Preserve the user's approved topic order and Prelim assessment boundaries.
''')

checks=json.loads((ROOT/('presentations/review/visual-teaching-2026-11-24/checks.json' if visual else 'presentations/review/basics-2026-11-24/checks.json')).read_text(encoding='utf-8'))
assert not checks.get('fails',[])
assert not checks['pageErrors']
assert sum(len(d['horizontalOverflow']) for d in checks['decks'])==0
assert sum(d['horizontalOverflow'] for d in checks['responsive'])==0
write('instructor/VALIDATION.md','''# Current EDP basics validation

Checked 24 November 2026 against the approved 21-module basics sequence.

| Scope | Observed result |
| --- | --- |
| All 21 module notes and HTML decks | Titles match the approved sequence; 21 decks and 300 slides |
| All 300 slides in headless Edge at 1440×900 | Navigation passed; no script errors or slide-level horizontal overflow |
| Complete code panels | Text matches the companion source, allowing Windows/browser newline normalization |
| Representative decks at 390×844 and 1280×720 with enlarged text | No slide-level horizontal overflow after the comparison-table fix |
| JavaScript and compiled TypeScript console examples M01–M08, M17, M19 | All expected outputs matched using Node 24.18.1 |
| TypeScript M06–M08 | Strict type check and build passed with TypeScript 5.9.3 and Node typings 24.10.0 |
| M09–M16, M18, M20, M21 browser examples | DOM updates, repeated actions, conversion, validation, keyboard details, nested targets, add/remove, plain-text rendering, listener cleanup, once and delegation passed |
| Integrated examples | Rejected input left stored rows unchanged; reload reset in-memory state |
| Quiz data | Odd modules through M19 have 10 questions each; M20 has 20 questions and two essay prompts |

Source evidence: presentations/review/basics-2026-11-24/checks.json and captured slides. Screenshots were reviewed for the retained theme, text, comparison tables, code and assessment layouts. Source panels and narrow comparison tables intentionally scroll.

These checks do not certify every projector/device, every enlarged-text state or every lab PC's Node version. Node is confirmed installed on all lab PCs by the instructor. TypeScript npm packages still need preparation. The fresh npm/tsx installation route was not exercised on every lab machine. These are in-memory classroom examples, without persistence or multi-user services.

The refreshed EDP_updated folder and ZIP contain the current notes, HTML decks, examples and guides. The offline lab launcher routes to the same basic examples. Previous advanced materials are archived under research/archive/course-before-basics-2026-11-24 and are outside the current requirements.
''')
if visual:
    write('instructor/VALIDATION.md',f'''# Current visual EDP deck validation

Checked 24 November 2026. All 21 modules follow the approved basics sequence. All {slide_count} HTML slides were checked at 1280×720 and 390×800 in dark and optional light modes using the measurement logic from the supplied lesson-slide-deck verifier, adapted to installed Node Playwright on Windows. The Python Playwright package was unavailable; this adaptation used the installed Edge/Chromium runtime.

No console/page errors, text below 16px at the tested baseline, slide-level horizontal overflow or unnamed visuals were reported. Navigation, synthetic side-button blocking, help, input shortcut isolation, copy-button presence, persistent 70%–200% zoom, Ctrl+wheel and trace-demo states passed. Every deck starts dark even under a light operating-system preference. L toggles the optional light theme.

All 47 JavaScript concept samples ran, all nine TypeScript samples passed strict compilation and execution, and all 26 complete HTML concept samples initialized without page errors. Shell setup commands were reviewed without reinstalling packages. The ten original console/compiled TypeScript references matched their updated currency-symbol outputs.

Evidence: presentations/review/visual-teaching-2026-11-24/checks.json, captured slides, and presentations/visual-build/sample-execution.json. Details and the design audit are in DECK_VISIBILITY_REPORT.md.

Not proven: visibility on a real projector, Safari/Firefox behavior, physical mouse side buttons, clipboard permissions and screen-reader behavior. Scrolling remains intentional in large source panels, tables and enlarged screenshot panels. All images show actual program/source content; teaching captures enlarge and restyle their presentation without changing program behavior.
''')

# Preserve the former distribution once, then create a clean current copy.
dist=local(ROOT/'EDP_updated'); archived=local(ARCHIVE/'EDP_updated')
if dist.exists() and not archived.exists(): shutil.move(str(dist),str(archived))
target=dist/'EDP';target.mkdir(parents=True,exist_ok=True)
def copy_file(src,dst):
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
for name in ['README.md','EDP_compiled contents.md']:
    copy_file(ROOT/name,target/name)
for folder in ['modules','examples/prelims','examples/basics','examples/ts-basics']:
    for src in (ROOT/folder).rglob('*'):
        if src.is_file() and not any(x in src.parts for x in ['node_modules','.git']):
            copy_file(src,target/src.relative_to(ROOT))
for folder,patterns in [('presentations',['EDP_M*.html','index.html','deck-manifest.json','README.md','classroom.css','highlight.mjs','build-decks.mjs','build-basics.mjs','build-visual.mjs','teaching-theme.css']),('instructor',['*.md'])]:
    for pattern in patterns:
        for src in (ROOT/folder).glob(pattern):copy_file(src,target/src.relative_to(ROOT))
for name in ['current-course.json','revise-course-basics.py','package-current-course.py','visual-samples.py','visual-samples.json']:
    copy_file(ROOT/'instructor/authoring'/name,target/'instructor/authoring'/name)
for folder in ['presentations/assets/learning','instructor/authoring/reference-skills/lesson-slide-deck']:
    for src in (ROOT/folder).rglob('*'):
        if src.is_file():copy_file(src,target/src.relative_to(ROOT))
# Keep only current validation in the distribution; previous reports stay in the archive.
for name in ['PRELIM_VALIDATION.md','PRESENTATION_MCQ_KEY.md']:
    stale=target/'instructor'/name
    if stale.exists():stale.unlink()
write('EDP_updated/EDP/CHANGELOG.md','''# Current distribution

24 November 2026: all 21 lessons and HTML decks now use the approved basics sequence. Includes revised descriptions, assessments, TypeScript starter, runnable examples and current validation. Open presentations/index.html. Older distribution contents are preserved in the main course archive.
''')

# Route the lab launcher to a synchronized copy without shipping dependency folders.
current=local(ROOT/'offline-lab/current')
for src in target.rglob('*'):
    if src.is_file():copy_file(src,current/src.relative_to(target))
write('offline-lab/lab.mjs','''import {createInterface} from 'node:readline/promises';
import {stdin,stdout} from 'node:process';
import {spawn} from 'node:child_process';
import {fileURLToPath,pathToFileURL} from 'node:url';
import path from 'node:path';
const base=path.join(fileURLToPath(new URL('.',import.meta.url)),'current');
const prompt=createInterface({input:stdin,output:stdout});
const n=Number(await prompt.question('Current EDP basics module (1-21): '));prompt.close();
if(!Number.isInteger(n)||n<1||n>21){console.error('Enter a module from 1 to 21.');process.exit(1);}
const id=String(n).padStart(2,'0');
console.log('Current lesson: '+path.join(base,'modules',`EDP_M${id}.md`));
if((n>=9&&n<=16)||[18,20,21].includes(n)){
 console.log('Open this HTML page in your browser:');
 console.log(pathToFileURL(path.join(base,'examples','basics',`m${id}.html`)).href);
 console.log('For the slides, open: '+pathToFileURL(path.join(base,'presentations',`EDP_M${id}.html`)).href);
}else{
 const file=n<=5?path.join(base,'examples','prelims',`m${id}.js`):n<=8?path.join(base,'examples','basics','dist',`m${id}.js`):path.join(base,'examples','basics',`m${id}.js`);
 if(n>=6&&n<=8)console.log('Running the supplied compiled TypeScript example. Check/rebuild changed .ts source using the TypeScript setup guide.');
 const child=spawn(process.execPath,[file],{stdio:'inherit'});child.on('exit',code=>process.exitCode=code??1);
}
''')
write('offline-lab/README.md','''# Current EDP basics computer lab

All PCs have Node.js installed. Open START-LAB.cmd and choose module 1–21. The launcher uses the synchronized current folder, not the old advanced files beside it.

M01–M05 run plain JavaScript. M06–M08 run the supplied compiled examples; prepare the compiler packages separately to check and rebuild student edits. Browser modules print the exact HTML page to open. M17 and M19 run console examples. Use current/presentations/index.html for all slides.

No RxJS, database, broker or internet service is needed for these basic programs. TypeScript's initial npm installation needs internet or a prepared cache. Older vendor and example files outside current are historical, preserved but not selected by this launcher.
''')

zip_path=local(ROOT/'EDP_updated.zip')
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for src in sorted(target.rglob('*')):
        if src.is_file():z.write(src,Path('EDP')/src.relative_to(target))

# Compare all copied lesson/deck hashes and all ZIP entries to the distribution.
for n in range(1,22):
    for rel in [f'modules/EDP_M{n:02}.md',f'presentations/EDP_M{n:02}.html']:
        expected=(ROOT/rel).read_bytes()
        assert (target/rel).read_bytes()==expected
        assert (current/rel).read_bytes()==expected
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None
    for src in target.rglob('*'):
        if src.is_file():assert z.read((Path('EDP')/src.relative_to(target)).as_posix())==src.read_bytes()
print(json.dumps({'distribution':str(target),'zip':str(zip_path),'modules':21,'decks':21,'copies_and_zip':'verified byte-for-byte'}))
