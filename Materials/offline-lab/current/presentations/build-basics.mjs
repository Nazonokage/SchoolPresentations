import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {highlight} from './highlight.mjs';
const dir=path.dirname(fileURLToPath(import.meta.url)),root=path.dirname(dir);
const records=JSON.parse(fs.readFileSync(path.join(root,'instructor/authoring/current-course.json'),'utf8'));
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
function inline(s){
  const codes=[];
  let t=s.replace(/`([^`]+)`/g,(_,x)=>`@@CODE${codes.push(x)-1}@@`);
  t=esc(t).replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>').replace(/\[([^\]]+)\]\(([^)]+)\)/g,(_,a,b)=>`<a href="${b.startsWith('http')?b:'../modules/'+b}">${a}</a>`);
  return t.replace(/@@CODE(\d+)@@/g,(_,n)=>`<code>${esc(codes[Number(n)])}</code>`);
}
const strip=s=>s.replace(/\[([^\]]+)\]\([^)]*\)/g,'$1').replace(/\*\*|`/g,'');
function blocks(s){
  return [...s.matchAll(/```[^\n]*\n[\s\S]*?```|(?:\|[^\n]*\n?)+|[^\n]+(?:\n(?!\s*\n|```|\|)[^\n]+)*/g)].map(x=>x[0].trim()).filter(Boolean);
}
function renderBlock(s){
  if(s.startsWith('```'))return `<pre class="standalone"><code>${highlight(s.replace(/^```[^\n]*\n/,'').replace(/```$/,'').trimEnd())}</code></pre>`;
  if(s.startsWith('|')){
    const rows=s.split('\n').filter(x=>x.trim()).map(x=>x.trim().slice(1,-1).split(/\|(?=(?:[^`]*`[^`]*`)*[^`]*$)/).map(x=>x.trim()));
    return `<div class="table-wrap"><table><thead><tr>${rows[0].map(x=>`<th>${inline(x)}</th>`).join('')}</tr></thead><tbody>${rows.slice(2).map(r=>`<tr>${r.map(x=>`<td>${inline(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  }
  if(/^[-\d]/.test(s)&&s.split('\n').every(x=>/^(?:- |\d+\. )/.test(x)))return `<ul>${s.split('\n').map(x=>`<li>${inline(x.replace(/^(?:- |\d+\. )/,''))}</li>`).join('')}</ul>`;
  return `<p>${inline(s)}</p>`;
}
const css=fs.readFileSync(path.join(dir,'classroom.css'),'utf8')+`
/* The current basics sequence keeps the original dark classroom theme. */
.body{max-width:1450px}.body>p,.body>ul{max-width:1200px}.table-wrap{max-width:100%;overflow:auto}.table-wrap table{min-width:640px}table{border-collapse:collapse;width:100%;font-size:calc(19px*var(--scale));line-height:1.4}td,th{text-align:left;vertical-align:top;border-bottom:1px solid var(--border);padding:12px 16px}th{color:var(--cyan)}td code{white-space:normal}.standalone{padding:22px 28px;background:#070d14;border-left:3px solid var(--cyan);max-height:57vh;overflow:auto}.body p code,.body li code{color:#f7ca88}.source-notes{max-width:1200px}.source-notes summary{margin:18px 0}.source-notes p{font-size:20px}.prompt-list{max-width:1250px}.prompt-list li{padding-left:8px;margin-bottom:22px;font-size:calc(23px*var(--scale))}.answer-list li{font-size:calc(21px*var(--scale));margin-bottom:18px}.code-layout{height:61vh;grid-template-columns:1.7fr 1fr}.code-layout aside p{font-size:21px}.slide{scroll-padding-top:30px}.assessment-note{color:var(--copper)}.route a{display:inline-block;margin:8px 22px 8px 0}.deck-index{height:auto}.deck-index main{height:auto;max-width:1250px;margin:45px auto;padding:0 25px}.deck-index td{font-size:20px}.deck-index h1{font-size:42px}.deck-index a{color:var(--cyan)}@media(max-width:800px){.code-layout{grid-template-columns:1fr;height:auto}.code-window{height:55vh}td,th{padding:8px;font-size:16px}h1{overflow-wrap:anywhere}.prompt-list li{font-size:21px}}
`;
const nav=`(()=>{const slides=[...document.querySelectorAll('.slide')];let at=0,size=1;function show(i){at=Math.max(0,Math.min(slides.length-1,i));slides.forEach((s,j)=>s.hidden=j!==at);document.querySelector('#count').textContent=(at+1)+' / '+slides.length;document.querySelector('#progress').style.width=((at+1)/slides.length*100)+'%';slides[at].scrollTop=0;history.replaceState(null,'','#'+at)}document.addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.target.closest('input,textarea,select,button,a,summary'))return;const moves={ArrowRight:at+1,ArrowLeft:at-1,Home:0,End:slides.length-1};if(e.key in moves){e.preventDefault();show(moves[e.key])}if(['+','=','-','0'].includes(e.key)){size=e.key==='0'?1:Math.max(1,Math.min(1.6,size+(e.key==='-'?-.1:.1)));document.documentElement.style.setProperty('--scale',size)}});document.addEventListener('contextmenu',e=>{if(e.target.closest('a,pre,code,input,textarea'))return;e.preventDefault();show(at+1)});document.addEventListener('mousedown',e=>{if(e.button===3||e.button===4){e.preventDefault();show(at+(e.button===4?1:-1))}},true);document.addEventListener('click',async e=>{const b=e.target.closest('[data-copy]');if(!b)return;try{await navigator.clipboard.writeText(document.getElementById(b.dataset.copy).textContent);b.textContent='Copied'}catch{b.textContent='Select source and press Ctrl+C'}});let x=null;document.addEventListener('touchstart',e=>{x=e.touches.length===1?e.touches[0].clientX:null},{passive:true});document.addEventListener('touchend',e=>{if(x!==null&&Math.abs(e.changedTouches[0].clientX-x)>90)show(at+(e.changedTouches[0].clientX<x?1:-1));x=null},{passive:true});show(Number(location.hash.slice(1))||0)})();`;
const manifests=[];
for(const d of records){
 const sid=String(d.n).padStart(2,'0'),slides=[];
 const add=(kind,title,body)=>slides.push({kind,title,body});
 const full=(relative,title)=>{const text=fs.readFileSync(path.join(root,relative),'utf8').trimEnd();const id='code-'+slides.length;add('COMPLETE FILE',title,`<div class="code-layout"><div class="code-window"><header><span>${esc(path.basename(relative))}</span><button type="button" data-copy="${id}">Copy</button></header><pre><code id="${id}" data-source="${esc(relative)}">${highlight(text)}</code></pre></div><aside><h3>Predict, run, explain</h3><p>Identify the input and predict the result before running.</p><p>Point to the statement or handler responsible for the change.</p><p>Make one independent modification and explain its effect.</p><p><a href="../${esc(relative)}">Open the complete file</a></p><p class="caption">The source panel scrolls. Copy preserves indentation.</p></aside></div>`)};
 add(`EVENT-DRIVEN PROGRAMMING · ${sid} · ${d.period.toUpperCase()}`,d.title,`<p class="intro">${esc(d.description)}</p><p>${d.n<=5?'JavaScript fundamentals':d.n<=8?'TypeScript fundamentals':d.n<=17?'Browser and event fundamentals':'Application, review and project readiness'}</p><p class="small">60–90 minutes · Predict, run, explain, modify</p>`);
 let route=d.n<=5?`<p>All lab PCs already have Node.js. Open a terminal in <code>examples/prelims</code>.</p><pre class="command">node m${sid}.js</pre><p>A fresh browser console is an alternative. No npm packages are needed.</p>`:d.ext==='ts'?`<p>Use <code>examples/basics</code>. Install the prepared project dependencies once, then:</p><pre class="command">npm run check\nnpm run build\nnode dist/m${sid}.js</pre><p>Check types separately from execution. The detailed TypeScript guide also explains the optional tsx runner.</p>`:d.fixture?`<p>Open <code>examples/basics/m${sid}.html</code> in a browser.</p><p>Keep its JavaScript companion beside it. It uses the browser DOM, so running that file with Node alone does not provide <code>document</code>.</p><p>No server or npm packages are needed for this page.</p>`:`<p>Open a terminal in <code>examples/basics</code>.</p><pre class="command">node m${sid}.js</pre><p>Predict the console output before you run.</p>`;
 add('SETUP','Running this lesson',route);
 for(const [title,text] of d.topics){
   const b=blocks(text),pages=[];let group=[],words=0;
   for(const block of b){
     const count=strip(block).split(/\s+/).length;
     if(block.startsWith('|')||block.startsWith('```')){if(group.length){pages.push(group);group=[];words=0}pages.push([block]);}
     else{if(words+count>125&&group.length){pages.push(group);group=[];words=0}group.push(block);words+=count;}
   }
   if(group.length)pages.push(group);
   // Long original Prelim notes stay accessible without reducing projected text.
   for(let i=0;i<pages.length;i++){
     const pg=pages[i];
     add('MAIN LESSON',title+(pages.length>1?` (${i+1}/${pages.length})`:''),pg.map(renderBlock).join(''));
   }
 }
 full(d.example,`Complete ${d.ext==='ts'?'TypeScript':'JavaScript'} program`);
 if(d.html)full(d.html,'HTML connected to the program');
 add('TRACE AND OBSERVE','Expected behavior',`<pre class="standalone"><code>${esc(d.output)}</code></pre><p class="caption">For interfaces, perform the described interactions. Mouse coordinates depend on where you click.</p>`);
 if(d.n===5){
   add('OPTIONAL PREVIEW','The four event terms',`<table><thead><tr><th>Term</th><th>Meaning</th></tr></thead><tbody><tr><td>Event</td><td>A signal dispatched when something happens.</td></tr><tr><td>Event listener</td><td>A function registered for a particular event.</td></tr><tr><td>Event object</td><td>Details about the occurrence, such as its source or key.</td></tr><tr><td>Event loop</td><td>The host coordinates queued work after current synchronous work finishes.</td></tr></tbody></table><p class="assessment-note">Orientation only. These terms are developed later and excluded from this Prelim quiz.</p>`);
   add('OPTIONAL PREVIEW','A button connected to a function',`<pre class="standalone"><code>${highlight('button.addEventListener("click", showOrder);')}</code></pre><p>Pass the function reference. A click invokes the handler, which updates the paragraph.</p><p><a href="../examples/prelims/event-preview.html">Open the small order-button example</a></p>`);
 }
 add('DEBUGGING','Common mistake and repair',`<p>${inline(d.mistake)}</p><p>Reproduce the problem, identify the responsible line, repair it, then repeat the same input.</p>`);
 if(d.qa.length){
   const batch=d.n===20?5:5;
   for(let i=0;i<d.qa.length;i+=batch)add('ASSESSMENT',d.n===20?'Applied project questions':`Quiz questions ${i+1}–${Math.min(i+batch,d.qa.length)}`,`<ol class="prompt-list" start="${i+1}">${d.qa.slice(i,i+batch).map(([q])=>`<li>${inline(q)}</li>`).join('')}</ol>`);
   if(d.n===20)add('WRITTEN EXPLANATION','Two short project essays',`<p>1. Trace one personal feature from input to visible output.</p><p>2. Explain one bug or invalid-input case and how you verified the repair.</p><p>Use concrete examples from your own code. Each essay: accuracy 2, example 1, reasoning 1, evidence 1.</p>`);
   for(let i=0;i<d.qa.length;i+=batch)add('INSTRUCTOR ANSWERS',`Answers ${i+1}–${Math.min(i+batch,d.qa.length)}`,`<ol class="answer-list" start="${i+1}">${d.qa.slice(i,i+batch).map(([,a])=>`<li>${inline(a)}</li>`).join('')}</ol>`);
 }else{
   add('INDEPENDENT APPLICATION',d.n===21?'Your solo mini-capstone':'Your coding activity',`<p>${inline(d.practice)}</p>`);
   add('SUBMISSION AND EXPLANATION',d.n===21?'Project readiness checklist':'Show your work',`<ul><li>Include runnable files and clear opening or execution instructions.</li><li>Demonstrate success and one invalid or boundary case.</li><li>Explain your independent change and the responsible lines.</li><li>State a limitation. Use the instructor’s announced submission channel and date.</li></ul><p class="caption">${d.n===21?'Project rubric: core 6, validation 4, personal change 4, explanation 4, setup 2.':'Coding rubric: behavior 4, edge cases 2, independent change/explanation 2, reproducible files 2.'}</p>`);
 }
 add('WRAP-UP','Explain the result and change one behavior',`<p>${inline(d.qa.length?d.practice:d.description)}</p><p class="route"><a href="../modules/EDP_M${sid}.md">Full lesson notes</a><a href="index.html">All 21 decks</a><a href="../modules/TYPESCRIPT_STARTER_GUIDE.md">TypeScript starter guide</a></p><details><summary>References</summary><p><a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide">MDN JavaScript</a>, <a href="https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener">DOM listeners</a>, <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model">execution model</a>, <a href="https://www.typescriptlang.org/docs/handbook/intro.html">TypeScript handbook</a></p></details>`);
 if(slides.length>25)throw Error(`M${sid}: ${slides.length} slides exceeds the classroom maximum`);
 const doc=`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="course-revision" content="basics-2026-11-24"><title>EDP ${sid}: ${esc(d.title)}</title><style>${css}</style></head><body><div id="progress"></div><main>${slides.map((s,i)=>`<section class="slide" ${i?'hidden':''}><div class="eyebrow">${esc(s.kind)}</div><h1>${esc(s.title)}</h1><div class="body">${s.body}</div></section>`).join('\n')}</main><span id="count"></span><script>${nav}</script></body></html>`;
 fs.writeFileSync(path.join(dir,`EDP_M${sid}.html`),doc);
 manifests.push({module:d.n,file:`EDP_M${sid}.html`,slides:slides.length,title:d.title,period:d.period,revision:'basics-2026-11-24'});
}
fs.writeFileSync(path.join(dir,'deck-manifest.json'),JSON.stringify(manifests,null,2));
fs.writeFileSync(path.join(dir,'index.html'),`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>EDP basics: 21 modules</title><style>${css}</style></head><body class="deck-index"><main><h1>Event-driven Programming basics</h1><p>Current 21-module sequence, revised 24 November 2026. JavaScript first, TypeScript next, then DOM events and a small project.</p><table><thead><tr><th>Module</th><th>Period</th><th>Lesson</th></tr></thead><tbody>${manifests.map(d=>`<tr><td>${String(d.module).padStart(2,'0')}</td><td>${esc(d.period)}</td><td><a href="${d.file}">${esc(d.title)}</a></td></tr>`).join('')}</tbody></table><p>Use arrow keys, Home/End, right-click, mouse side buttons or touch swipe inside a deck. + / - / 0 changes text size. Source panels scroll and include Copy. Answer slides follow quizzes.</p><p><a href="../EDP_compiled%20contents.md">Complete contents and descriptions</a> · <a href="../modules/TYPESCRIPT_STARTER_GUIDE.md">TypeScript starter guide</a></p></main></body></html>`);
console.log(JSON.stringify(manifests.map(d=>({module:d.module,slides:d.slides}))));
