// Windows/Node adaptation of the supplied verify_deck.py using the same text/overflow measurement.
const {chromium}=require('C:/Users/Someone/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'../..'),out=path.join(root,'presentations/review/visual-teaching-2026-11-24');fs.mkdirSync(out,{recursive:true});
const original=fs.readFileSync(path.join(__dirname,'reference-skills/lesson-slide-deck/scripts/verify_deck.py'),'utf8');
const measure='('+original.match(/MEASURE = r'''([\s\S]*?)'''/)[1]+')()';
const manifest=JSON.parse(fs.readFileSync(path.join(root,'presentations/deck-manifest.json'),'utf8'));
const samples=JSON.parse(fs.readFileSync(path.join(__dirname,'visual-samples.json'),'utf8'));
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const result={decks:[],responsive:[],pageErrors:[],fails:[],warnings:[],samplePages:0,source:'supplied lesson-slide-deck verifier, adapted to installed Node Playwright on Windows'};
 try{
  for(const d of manifest){
   const id=String(d.module).padStart(2,'0'),item={module:d.module,slides:d.slides,horizontalOverflow:[],images:0,conceptSamples:0,schemes:[]};
   for(const [width,height,scheme] of [[1280,720,'light'],[1280,720,'dark'],[390,800,'light'],[390,800,'dark']]){
    const ctx=await browser.newContext({viewport:{width,height},colorScheme:scheme,reducedMotion:'reduce'}),p=await ctx.newPage();
    p.on('pageerror',e=>result.pageErrors.push(`M${id}: ${e.message}`));
    p.on('console',m=>{if(m.type()==='error')result.pageErrors.push(`M${id}: ${m.text()}`)});
    await p.goto(pathToFileURL(path.join(root,`presentations/EDP_M${id}.html`)).href);
    assert.equal(await p.locator('html').getAttribute('data-theme'),'dark');
    if(scheme==='light')await p.keyboard.press('l');
    await p.evaluate(()=>localStorage.removeItem('deck-zoom'));await p.keyboard.press('Control+0');
    const total=await p.locator('.s').count();assert.equal(total,d.slides);
    assert.equal(await p.locator('.s[aria-hidden=false]').count(),1);
    const html=await p.content();assert(html.includes('scrollbar-color')&&html.includes('::-webkit-scrollbar'));
    const bg=await p.locator('body').evaluate(e=>getComputedStyle(e).backgroundColor);
    let small=0,wide=0;const contrasts=[];
    for(let i=0;i<total;i++){
     if(i)await p.keyboard.press('ArrowRight');
     assert.equal((await p.locator('#ctr').textContent()).split('·')[0].trim(),`${i+1} / ${total}`);
     const m=await p.evaluate(measure);
     if(m.small?.length){small+=m.small.length;result.fails.push(`M${id} ${width} ${scheme} slide ${i+1}: small ${m.small.join('; ')}`)}
     if(m.ox){wide++;result.fails.push(`M${id} ${width} ${scheme} slide ${i+1}: horizontal overflow`)}
     if(m.contrast?.length)contrasts.push({slide:i+1,items:m.contrast});
     if(m.noname)result.fails.push(`M${id} slide ${i+1}: unnamed visual`);
     if(m.eb?.includes('uppercase'))result.fails.push(`M${id}: uppercase eyebrow`);
     if(width===1280&&scheme==='dark'){
      const heading=await p.locator('.s.on h1,.s.on h2').textContent();
      const kind=await p.locator('.s.on .eb').textContent();
      if(i===0||kind==='Concept and sample'&&i===2||kind==='Real-life scenario'||kind==='Activity'&&heading.startsWith('Questions 1')||kind==='Hands-on activity'){
       await p.screenshot({path:path.join(out,`m${id}-${String(i).padStart(2,'0')}.png`),animations:'disabled'});
      }
     }
    }
    item.schemes.push({width,height,scheme,smallText:small,horizontalOverflow:wide,background:bg,contrastWarnings:contrasts});
    result.responsive.push({module:d.module,width,scheme,horizontalOverflow:wide});
    if(width===1280&&scheme==='light'){
     item.images=await p.locator('.s img').count();assert.equal(item.images,2);
     item.conceptSamples=await p.locator('[data-sample-id]').count();assert(item.conceptSamples>=4);
     const sources=await p.locator('.code[data-source]').evaluateAll(ns=>ns.map(n=>({path:n.dataset.source,text:n.querySelector('pre').textContent})));
     for(const s of sources)assert.equal(s.text,fs.readFileSync(path.join(root,s.path),'utf8').replaceAll('\r','').trimEnd());
     assert.equal(await p.locator('.code:not(:has(button))').count(),0);
     await p.keyboard.press('Home');assert((await p.locator('#ctr').textContent()).startsWith('1 /'));
     await p.keyboard.press(' ');assert((await p.locator('#ctr').textContent()).startsWith('2 /'));
     await p.keyboard.press('PageDown');assert((await p.locator('#ctr').textContent()).startsWith('3 /'));
     await p.keyboard.press('PageUp');assert((await p.locator('#ctr').textContent()).startsWith('2 /'));
     await p.keyboard.press('Home');
     const fire=async(kind,button)=>p.evaluate(([kind,button])=>{const e=new MouseEvent(kind,{button,bubbles:true,cancelable:true});document.body.dispatchEvent(e);return e.defaultPrevented},[kind,button]);
     assert(await fire('mousedown',4));assert((await p.locator('#ctr').textContent()).startsWith('2 /'));
     assert(await fire('mousedown',3));assert((await p.locator('#ctr').textContent()).startsWith('1 /'));
     for(const kind of ['mouseup','auxclick'])for(const b of [3,4])assert(await fire(kind,b));
     assert(await p.evaluate(()=>{const e=new MouseEvent('contextmenu',{bubbles:true,cancelable:true});document.body.dispatchEvent(e);return e.defaultPrevented}));
     await p.keyboard.press('Home');await p.keyboard.press('Control+=');assert((await p.locator('#ctr').textContent()).includes('110%'));
     await p.keyboard.press('Control+0');assert(!(await p.locator('#ctr').textContent()).includes('%'));
     for(let i=0;i<6;i++)await p.keyboard.press('Control+-');assert((await p.locator('#ctr').textContent()).includes('70%'));
     let m=await p.evaluate(measure);assert.equal(m.small.length,0);
     await p.keyboard.press('Control+0');for(let i=0;i<13;i++)await p.keyboard.press('Control+=');assert((await p.locator('#ctr').textContent()).includes('200%'));
     m=await p.evaluate(measure);if(m.ox)result.fails.push(`M${id}: 200% zoom overflow`);
     await p.reload();assert((await p.locator('#ctr').textContent()).includes('200%'));
     await p.keyboard.press('Control+0');await p.keyboard.press('?');assert(await p.locator('#help').evaluate(e=>e.classList.contains('on')));await p.keyboard.press('Escape');
     // Jump by actual keyboard navigation to the one trace demo.
     await p.keyboard.press('Home');const traceIndex=await p.locator('.s').evaluateAll(ns=>ns.findIndex(s=>s.querySelector('.stepper')));
     for(let i=0;i<traceIndex;i++)await p.keyboard.press('ArrowRight');
     const trace=p.locator('.s.on .stepper');assert(await trace.getByRole('button',{name:'Back',exact:true}).isDisabled());
     const next=trace.getByRole('button',{name:'Next step',exact:true});await next.click();await next.click();await next.click();assert(await next.isDisabled());assert((await trace.locator('[role=status]').textContent()).includes('(done)'));
     const input=p.locator('.s.on input');await input.focus();const before=await p.locator('#ctr').textContent();await p.keyboard.press('ArrowRight');assert.equal(await p.locator('#ctr').textContent(),before);await input.fill('My prediction');
     await input.evaluate(e=>e.blur());await p.mouse.wheel(0,300);
     await p.keyboard.down('Control');await p.mouse.wheel(0,-100);await p.keyboard.up('Control');assert((await p.locator('#ctr').textContent()).includes('110%'));await p.keyboard.press('Control+0');
    }
    await ctx.close();
   }
   assert.notEqual(item.schemes[0].background,item.schemes[1].background);
   result.decks.push(item);
   console.log(`M${id}: checked all ${d.slides} slides in desktop/mobile light/dark.`);
  }
  // All complete HTML samples parse and initialize without runtime errors.
  const p=await browser.newPage();let active='';p.on('pageerror',e=>result.fails.push(`${active}: ${e.message}`));
  const temp=path.join(root,'examples/basics/__visual-sample-check.html');
  for(const group of Object.values(samples))for(const s of group)if(s.lang==='html'){
   active=s.id;fs.writeFileSync(temp,s.code);await p.goto(pathToFileURL(temp).href);result.samplePages++;
  }
  fs.unlinkSync(temp);
  result.passed=!result.fails.length&&!result.pageErrors.length;
  fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2));
  console.log(JSON.stringify({passed:result.passed,modules:result.decks.length,slides:manifest.reduce((s,d)=>s+d.slides,0),htmlSamples:result.samplePages,fails:result.fails,pageErrors:result.pageErrors}));
  if(!result.passed)process.exitCode=1;
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
