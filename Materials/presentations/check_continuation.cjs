const {chromium}=require('C:/Users/Someone/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'..'),out=path.join(root,'instructor/continuation-2026-11-24/browser');fs.mkdirSync(out,{recursive:true});
const source=fs.readFileSync(path.join(root,'../EDP/instructor/authoring/reference-skills/lesson-slide-deck/scripts/verify_deck.py'),'utf8');
const measure='('+source.match(/MEASURE = r'''([\s\S]*?)'''/)[1]+')()';
const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,'deck-manifest.json'),'utf8'));
const expected=JSON.parse(fs.readFileSync(path.join(root,'instructor/continuation-2026-11-24/lesson-data.json'),'utf8'));
(async()=>{const b=await chromium.launch({channel:'msedge',headless:true});
 const result={decks:[],opener:[],fails:[],pageErrors:[],warnings:[],scope:'M06–M21 complete visibility/navigation checks; M00–M05 preservation and opening checks only.'};
 try{
  for(const d of manifest){
   if(d.module<6){const p=await b.newPage();p.on('pageerror',e=>result.pageErrors.push(e.message));await p.goto(pathToFileURL(path.join(__dirname,d.file)).href);result.opener.push({module:d.module,opened:true,slides:await p.locator('.s').count()});await p.close();continue}
   const row={module:d.module,slides:d.slides,states:[]};
   for(const [w,h,mode] of [[1280,720,'dark'],[1280,720,'light'],[390,800,'dark'],[390,800,'light']]){
    const c=await b.newContext({viewport:{width:w,height:h},colorScheme:mode,reducedMotion:'reduce'}),p=await c.newPage();
    p.on('pageerror',e=>result.pageErrors.push(`M${d.module}: ${e.message}`));
    await p.goto(pathToFileURL(path.join(__dirname,d.file)).href);assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');
    if(mode==='light')await p.keyboard.press('l');
    const count=await p.locator('.s').count();assert.equal(count,d.slides);
    let small=0,wide=0,contrast=0;
    for(let i=0;i<count;i++){
     if(i)await p.keyboard.press('ArrowRight');assert.equal((await p.locator('#ctr').textContent()).split('·')[0].trim(),`${i+1} / ${count}`);
     const m=await p.evaluate(measure);
     if(m.small?.length){small+=m.small.length;result.fails.push(`M${d.module} ${w} ${mode} slide ${i+1}: ${m.small.join('; ')}`)}
     if(m.ox){wide++;result.fails.push(`M${d.module} ${w} ${mode} slide ${i+1}: horizontal overflow`)}
     if(m.noname)result.fails.push(`M${d.module}: unnamed visual`);
     if(m.contrast?.length){contrast+=m.contrast.length;result.warnings.push({module:d.module,width:w,mode,slide:i+1,contrast:m.contrast})}
     if(w===1280&&mode==='dark'){
      const eb=await p.locator('.s.on .eb').textContent();
      if(i===0||i===3||eb==='Complete program'||eb==='Predict then trace'||eb==='Individual assessment'&&i===await p.locator('.s').evaluateAll(ns=>ns.findIndex(s=>s.querySelector('.eb')?.textContent==='Individual assessment'))){
       await p.screenshot({path:path.join(out,`m${String(d.module).padStart(2,'0')}-${String(i).padStart(2,'0')}.png`),animations:'disabled'});
      }
     }
    }
    row.states.push({width:w,height:h,mode,smallText:small,horizontalOverflow:wide,contrastWarnings:contrast});
    if(w===1280&&mode==='dark'){
     assert.equal(await p.locator('.code:not(:has(button))').count(),0);
     assert.equal(await p.locator('.s img').count(),1);
     for(const s of await p.locator('.code[data-source]').evaluateAll(ns=>ns.map(n=>({file:n.dataset.source,text:n.querySelector('pre').textContent}))))assert.equal(s.text,fs.readFileSync(path.join(root,s.file),'utf8').replaceAll('\r','').trimEnd());
     const course=expected.find(x=>x.n===d.module),questions=await p.locator('.assessment li').count();assert.equal(questions,course.qa.length);
     if(course.modes['3'])assert((await p.locator('body').textContent()).includes('150–250')||(await p.locator('body').textContent()).includes('Mode 3'));
     await p.keyboard.press('Home');await p.keyboard.press(' ');assert((await p.locator('#ctr').textContent()).startsWith('2 /'));await p.keyboard.press('PageDown');assert((await p.locator('#ctr').textContent()).startsWith('3 /'));await p.keyboard.press('PageUp');assert((await p.locator('#ctr').textContent()).startsWith('2 /'));
     await p.keyboard.press('Control+=');assert((await p.locator('#ctr').textContent()).includes('110%'));await p.reload();assert((await p.locator('#ctr').textContent()).includes('110%'));await p.keyboard.press('Control+0');
     for(let i=0;i<6;i++)await p.keyboard.press('Control+-');assert((await p.locator('#ctr').textContent()).includes('70%'));assert.equal((await p.evaluate(measure)).small.length,0);await p.keyboard.press('Control+0');
     for(let i=0;i<12;i++)await p.keyboard.press('Control+=');assert((await p.locator('#ctr').textContent()).includes('200%'));if((await p.evaluate(measure)).ox)result.fails.push(`M${d.module}: 200% zoom overflow`);await p.keyboard.press('Control+0');
     await p.keyboard.press('?');assert(await p.locator('#help').evaluate(e=>e.classList.contains('on')));await p.keyboard.press('Escape');
     await p.evaluate(()=>{const input=document.createElement('input');input.id='typing-check';document.querySelector('.s.on').append(input);input.focus()});const before=await p.locator('#ctr').textContent();await p.keyboard.press('ArrowRight');assert.equal(await p.locator('#ctr').textContent(),before);await p.locator('#typing-check').evaluate(e=>e.remove());
     await p.keyboard.press('Home');const fire=(kind,button)=>p.evaluate(([k,btn])=>{const e=new MouseEvent(k,{button:btn,bubbles:true,cancelable:true});document.body.dispatchEvent(e);return e.defaultPrevented},[kind,button]);assert(await fire('mousedown',4));assert((await p.locator('#ctr').textContent()).startsWith('2 /'));assert(await fire('mousedown',3));assert((await p.locator('#ctr').textContent()).startsWith('1 /'));for(const k of ['mouseup','auxclick'])for(const btn of [3,4])assert(await fire(k,btn));
    }
    await c.close();
   }
   result.decks.push(row);console.log(`M${String(d.module).padStart(2,'0')}: ${d.slides} slides checked in desktop/mobile dark/light.`);
  }
  result.passed=!result.fails.length&&!result.pageErrors.length;fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2));
  console.log(JSON.stringify({passed:result.passed,newDecks:result.decks.length,newSlides:result.decks.reduce((s,x)=>s+x.slides,0),existingOpeners:result.opener.length,fails:result.fails,pageErrors:result.pageErrors,contrastWarnings:result.warnings.length}));if(!result.passed)process.exitCode=1;
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});
