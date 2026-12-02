import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
const dir=path.dirname(fileURLToPath(import.meta.url)),root=path.dirname(dir);
const course=JSON.parse(fs.readFileSync(path.join(root,'instructor/authoring/current-course.json'),'utf8'));
const samples=JSON.parse(fs.readFileSync(path.join(root,'instructor/authoring/visual-samples.json'),'utf8'));
const ref=path.join(root,'instructor/authoring/reference-skills/lesson-slide-deck');
const build=path.join(dir,'visual-build');fs.mkdirSync(build,{recursive:true});
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
function inline(s){const saved=[];let t=s.replace(/`([^`]+)`/g,(_,c)=>`@@CODE${saved.push(c)-1}@@`);t=esc(t).replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>').replace(/\[([^\]]+)\]\(([^)]+)\)/g,(_,a,b)=>`<a href="${b.startsWith('http')?b:'../modules/'+b}">${a}</a>`);return t.replace(/@@CODE(\d+)@@/g,(_,i)=>`<code>${esc(saved[i])}</code>`)}
const image=(n,kind)=>`data:image/png;base64,${fs.readFileSync(path.join(dir,`assets/learning/m${String(n).padStart(2,'0')}-${kind}.png`)).toString('base64')}`;
function code(source,name,lang='js',attrs=''){return `<div class="code" data-lang="${lang}" data-name="${esc(name)}" ${attrs}><pre>${esc(source)}</pre></div>`}
function paragraphs(text){return text.replace(/```[^\n]*\n[\s\S]*?```/g,'').split(/\n\s*\n/).map(x=>x.trim()).filter(x=>x&&!x.startsWith('|'))}
function tableRows(text){const table=text.match(/(?:^\|[^\n]*\n?)+/m)?.[0];if(!table)return null;return table.trim().split('\n').map(x=>x.trim().slice(1,-1).split(/\|(?=(?:[^`]*`[^`]*`)*[^`]*$)/).map(y=>y.trim()))}
const table=(rows)=>`<div class="table-wrap"><table><thead><tr>${rows[0].map(x=>`<th>${inline(x)}</th>`).join('')}</tr></thead><tbody>${rows.slice(2).map(r=>`<tr>${r.map(x=>`<td>${inline(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
let shell=fs.readFileSync(path.join(ref,'assets/deck-shell.html'),'utf8');
// Keep native button activation usable and never claim a failed copy succeeded.
shell=shell.replace("if(typing(e.target))return;var k=e.key;", "if(typing(e.target))return;var k=e.key;if(k===' '&&e.target.closest('button,summary,a'))return;");
shell=shell.replace("if(navigator.clipboard)navigator.clipboard.writeText(src).then(done,done);else done()", "var failed=function(){b.textContent='Select source and copy';b.classList.remove('done')};if(navigator.clipboard)navigator.clipboard.writeText(src).then(done,failed);else failed()");
shell=shell.replace("sp.className='mu';", "sp.className='mu';sp.setAttribute('role','status');");
shell=shell.replace("try{z=parseFloat(localStorage.getItem('deck-zoom'))||1}catch(e){}", "var theme='dark';try{z=parseFloat(localStorage.getItem('deck-zoom'))||1;theme=localStorage.getItem('deck-theme')||'dark'}catch(e){}document.documentElement.dataset.theme=theme;document.addEventListener('keydown',function(e){if(!typing(e.target)&&!e.ctrlKey&&!e.metaKey&&e.key.toLowerCase()==='l'){theme=theme==='dark'?'light':'dark';document.documentElement.dataset.theme=theme;try{localStorage.setItem('deck-theme',theme)}catch(e){}}});");
shell=shell.replace('?: this panel', 'L: optional light/dark mode<br>?: this panel');
const shellPath=path.join(build,'deck-shell.html');fs.writeFileSync(shellPath,shell);
const manifests=[];
for(const d of course){
 const sid=String(d.n).padStart(2,'0'),slides=[];
 const add=(kind,title,body)=>slides.push(`<section class="s"><div class="eb">${esc(kind)}</div><h2>${esc(title)}</h2>${body}</section>`);
 slides.push(`<section class="s"><div class="eb">Event-driven programming · ${d.period} · Module ${sid}</div><div class="hero"><div><h1>${esc(d.title)}</h1><p>${esc(d.description)}</p><p class="caption">Predict, run, explain, modify.</p></div><figure><div class="image-frame"><img src="${image(d.n,'source')}" alt="Actual source excerpt from module ${sid}, enlarged for teaching"></div><figcaption>A real excerpt from the supplied program. The complete file appears later.</figcaption></figure></div></section>`);
 let run=d.n<=5?`node m${sid}.js`:d.ext==='ts'?`npm run check\nnpm run build\nnode dist/m${sid}.js`:d.fixture?`Open m${sid}.html in a browser.`:`node m${sid}.js`;
 add('Preview','Goals and how to run',`<div class="g2"><div><ul class="goals">${d.topics.slice(0,4).map(([t])=>`<li>${esc(t)}</li>`).join('')}</ul></div><div>${code(run,'Lesson commands',d.fixture?'none':'sh')}<p class="example-note">${d.n<=5?'Use examples/prelims. Node.js is installed on all lab PCs.':d.ext==='ts'?'Use examples/basics. Prepare TypeScript packages separately. Checking and execution are different operations.':d.fixture?'Keep the HTML and JavaScript companions together. This example needs the browser DOM.':'Use examples/basics. Predict the output first.'}</p></div></div>`);
 for(let j=0;j<d.topics.length;j++){
  const [title,text]=d.topics[j],sample=samples[String(d.n)][j]||samples[String(d.n)][0];
  const rows=tableRows(text);
  if(rows){
   const chunks=[];for(let k=2;k<rows.length;k+=4)chunks.push([rows[0],rows[1],...rows.slice(k,k+4)]);
   chunks.forEach((r,i)=>add('Main lesson',title+ (chunks.length>1?` · comparison ${i+1}`:''),table(r)));
  }
  const paras=paragraphs(text),first=paras[0]||'Use the sample to connect the concept to a result.';
  add('Concept and sample',title,`<div class="lesson-row"><div class="lesson-copy"><p>${inline(first)}</p><p class="example-note">${esc(sample.note)}</p>${paras.length>1?`<details class="source-notes"><summary>More explanation</summary>${paras.slice(1).map(p=>`<p>${inline(p)}</p>`).join('')}</details>`:''}</div>${code(sample.code,'Try this sample',sample.lang,`data-sample-id="${sample.id}"`)}</div>`);
 }
 const full=fs.readFileSync(path.join(root,d.example),'utf8').replaceAll('\r','').trimEnd();
 add('Complete program','The pieces working together',`<div class="row">${code(full,path.basename(d.example),d.ext==='ts'?'ts':'js',`data-source="${d.example}"`)}<div><h3>Read the program in order</h3><p>Find the inputs, state, calculation and output.</p><p>${esc(d.mistake)}</p><p><a href="../${d.example}">Open the complete source</a>${d.html?` · <a href="../${d.html}">Open the HTML companion</a>`:''}</p></div></div>`);
 add('Real-life scenario','What the working program shows',`<div class="observed"><figure><div class="image-frame"><img src="${image(d.n,'observed')}" alt="Observed result of running the module ${sid} example"></div><figcaption>${d.fixture?'Actual browser program, enlarged for teaching.':'Actual program output captured from Node execution.'}</figcaption></figure><div><p>${esc(d.output)}</p><p class="caption">Identify the line responsible for one visible result.</p></div></div>`);
 let trace=d.fixture?['The user activates the control.','The registered handler reads or updates state.','The page displays the result.']:d.n===17?['A prints during synchronous work.','C prints before the current work finishes.','B prints when the timer callback can run.']:['Read the input values and their types.','Execute the function, expression or loop.','Compare the printed result with your prediction.'];
 add('Predict then trace','One interaction, step by step',`<div class="stepper"><ol>${trace.map(t=>`<li>${esc(t)}</li>`).join('')}</ol></div><label class="demo-label">Your prediction<input type="text" aria-label="Your prediction for this module" placeholder="Type your prediction before stepping"></label><p class="caption">The stepper reveals the sequence. Run the linked program to test your own change.</p>`);
 add('Key definitions','Remember these relationships',`<p class="definition">${esc(d.n<=5?'Values enter expressions and functions. The result becomes the next value or output.':d.n<=8?'Types describe expected values. Runtime checks still validate actual external input.':'An event invokes a handler. The handler uses data and changes the visible result.')}</p><p>${esc(d.n===17?'A timer schedules later work; it does not pause the whole program.':d.n<=8?'Return supplies a result to the caller. Printing shows it to the learner.':'State is the stored data. Rendering displays that state.')}</p>`);
 add('Recap','Before the activity',`<ul><li>Explain ${esc(d.topics[0][0].toLowerCase())} using the sample.</li><li>Predict one result and point to the responsible line.</li><li>Make an independent change and show a boundary or invalid case.</li></ul>`);
 if(d.qa.length){
  for(let i=0;i<d.qa.length;i+=4)add('Activity',`Questions ${i+1}–${Math.min(i+4,d.qa.length)}`,`<ol class="assessment" start="${i+1}">${d.qa.slice(i,i+4).map(([q])=>`<li>${inline(q)}</li>`).join('')}</ol>`);
  if(d.n===20)add('Project explanation','Two short essays',`<p>1. Trace one personal feature from input to visible output.</p><p>2. Explain a bug or invalid-input case and how you verified the repair.</p><p>Use concrete examples from your code.</p>`);
  for(let i=0;i<d.qa.length;i+=4)add('Answer key',`Answers ${i+1}–${Math.min(i+4,d.qa.length)}`,`<ol class="answers" start="${i+1}">${d.qa.slice(i,i+4).map(([q,a])=>`<li>${inline(a)}${a.length<35?`<span class="reason">${esc(/typeof|type|annotation|declaration|index|property|DOM|event/i.test(q)?'The value or operation has the type or role named in the question.':/return|total|sum|count|times|output|calculate|25|75|100/i.test(q)?'Trace the stated inputs through the expression or loop in the sample.':'Apply the matching definition or behavior demonstrated in the lesson.')}</span>`:''}</li>`).join('')}</ol>`);
 }else{
  add('Hands-on activity',d.n===21?'Build and explain your solo project':'Your independent coding task',`<p>${inline(d.practice)}</p>`);
  add('Review guide','How your work is checked',`<ul><li>Required behavior and visible result.</li><li>Invalid or boundary behavior.</li><li>An independent change you can explain.</li><li>Runnable files and exact setup instructions.</li></ul><p class="caption">Use the instructor’s announced submission channel and date.</p>`);
 }
 add('Next steps','Keep your working version',`<p>${d.n===21?'Bring your runnable project, setup notes and evidence. Explain one personal feature and one limitation.':`Next: ${esc(course[d.n]?.title||'project readiness')}. Keep this working example and explain one change in your own words.`}</p><p class="definition">Remember: predict, run, explain, modify.</p><p><a href="../modules/EDP_M${sid}.md">Full lesson notes</a> · <a href="index.html">All modules</a> · <a href="../modules/TYPESCRIPT_STARTER_GUIDE.md">TypeScript guide</a></p>`);
 const fragments=path.join(build,`m${sid}-slides.html`);fs.writeFileSync(fragments,slides.join('\n'));
 const output=path.join(dir,`EDP_M${sid}.html`);
 const result=spawnSync('python',[path.join(ref,'scripts/build_deck.py'),'--slides',fragments,'--theme',path.join(dir,'teaching-theme.css'),'--title',`EDP ${sid}: ${d.title}`,'--shell',shellPath,'--out',output],{encoding:'utf8'});
 if(result.status!==0)throw Error(result.stderr||result.stdout);
 manifests.push({module:d.n,file:`EDP_M${sid}.html`,title:d.title,period:d.period,slides:slides.length,revision:'visual-teaching-2026-11-24',images:2,conceptSamples:d.topics.length});
}
fs.writeFileSync(path.join(dir,'deck-manifest.json'),JSON.stringify(manifests,null,2));
fs.writeFileSync(path.join(build,'verification-meta.json'),JSON.stringify({modules:21,images:42,samples:86,bodyPixels:30,codePixels:26,minLabelPixels:24,zoom:[.7,2]},null,2));
// Keep the index readable without external fonts or scripts.
const theme=fs.readFileSync(path.join(dir,'teaching-theme.css'),'utf8');
fs.writeFileSync(path.join(dir,'index.html'),`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>EDP basics: visual lesson decks</title><style>${theme}body{margin:0;padding:35px;font-family:'Segoe UI',sans-serif;background:var(--bg);color:var(--tx)}main{max-width:1200px;margin:auto}ol{padding-left:38px}li{margin-bottom:22px}a{font-size:28px}</style></head><body><main><h1>Event-driven programming basics</h1><p>All 21 modules, with enlarged scalable text, concept samples and real program images.</p><p>Ctrl + / − / 0 or Ctrl + wheel adjusts text from 70% to 200%. Press ? for shortcuts inside a deck.</p><ol>${manifests.map(d=>`<li><a href="${d.file}">${esc(d.title)}</a> <span class="caption">${d.period}</span></li>`).join('')}</ol></main></body></html>`);
console.log(JSON.stringify(manifests.map(d=>({module:d.module,slides:d.slides,images:d.images,samples:d.conceptSamples}))));
