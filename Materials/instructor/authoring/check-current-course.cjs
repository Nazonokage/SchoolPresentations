const {chromium}=require('C:/Users/Someone/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'../..'),review=path.join(root,'presentations/review/basics-2026-11-24');
fs.mkdirSync(review,{recursive:true});
const data=JSON.parse(fs.readFileSync(path.join(root,'instructor/authoring/current-course.json'),'utf8'));
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const p=await browser.newPage({viewport:{width:1440,height:900}}),errors=[],report=[],apps=[];
 p.on('pageerror',e=>errors.push(e.message));
 try{
  // Retained template evidence, followed by every revised slide.
  await p.goto(pathToFileURL(path.join(root,'research/archive/course-before-basics-2026-11-24/presentations/EDP_M01.html')).href);
  await p.screenshot({path:path.join(review,'previous-template.png')});
  for(const d of data){
   const sid=String(d.n).padStart(2,'0');
   await p.goto(pathToFileURL(path.join(root,`presentations/EDP_M${sid}.html`)).href);
   assert((await p.title()).includes(d.title));
   const count=await p.locator('.slide').count();assert(count<=25);
   const sources=await p.locator('code[data-source]').evaluateAll(nodes=>nodes.map(n=>({source:n.dataset.source,text:n.textContent})));
   for(const s of sources)assert.equal(s.text,fs.readFileSync(path.join(root,s.source),'utf8').replaceAll('\r','').trimEnd());
   const overflow=[];
   for(let i=0;i<count;i++){
    if(i)await p.keyboard.press('ArrowRight');
    assert.equal(await p.locator('#count').textContent(),`${i+1} / ${count}`);
    const metrics=await p.locator('.slide:not([hidden])').evaluate(s=>({wide:s.scrollWidth>s.clientWidth+2,height:s.scrollHeight,visible:s.clientHeight,title:s.querySelector('h1').textContent}));
    if(metrics.wide)overflow.push(i);
    await p.screenshot({path:path.join(review,`m${sid}-${String(i).padStart(2,'0')}.png`)});
   }
   await p.keyboard.press('Home');assert.equal(await p.locator('#count').textContent(),`1 / ${count}`);
   await p.keyboard.press('End');assert.equal(await p.locator('#count').textContent(),`${count} / ${count}`);
   await p.keyboard.press('Home');await p.mouse.click(1300,700,{button:'right'});assert.equal(await p.locator('#count').textContent(),`2 / ${count}`);
   await p.keyboard.press('+');assert.equal(await p.locator('html').evaluate(e=>e.style.getPropertyValue('--scale')),'1.1');
   report.push({module:d.n,title:d.title,slides:count,codeSources:sources.length,horizontalOverflow:overflow});
  }
  async function open(n){await p.goto(pathToFileURL(path.join(root,`examples/basics/m${String(n).padStart(2,'0')}.html`)).href)}
  async function text(expected){assert.equal(await p.locator('#message').textContent(),expected)}
  await open(9);assert.equal(await p.locator('#heading').textContent(),'JavaScript is connected');await text('The DOM update worked.');apps.push('M09 DOM update');
  await open(10);await p.locator('#increase').click();await p.locator('#increase').click();await text('Count: 2');apps.push('M10 repeated clicks');
  await open(11);await p.locator('#quantity').fill('3');await p.locator('button[type=submit]').click();await text('Total: ₱75');await p.locator('#quantity').fill('0');await p.locator('button[type=submit]').click();await text('Enter a positive quantity.');apps.push('M11 conversion and invalid input');
  await open(12);await p.locator('#key-input').press('Enter');await text('Key: Enter');await p.locator('#label').click();await text('Target: label; listener: inspect');apps.push('M12 keyboard and nested mouse target');
  await open(13);await p.locator('#score').fill('75');await p.locator('button').click();await text('Saved: 75');for(const v of ['','abc','-1','101']){await p.locator('#score').fill(v);await p.locator('button').click();await text('Enter a score from 0 to 100.');assert.equal(await p.evaluate(()=>savedScore),75)}for(const v of ['0','100']){await p.locator('#score').fill(v);await p.locator('button').click();await text(`Saved: ${v}`)}apps.push('M13 boundaries and unchanged rejected state');
  await open(14);for(const v of ['<b>Read</b>','Practice']){await p.locator('#title').fill(v);await p.locator('button[type=submit]').click()}assert.equal(await p.locator('#tasks li').count(),2);assert.equal(await p.locator('#tasks b').count(),0);await p.locator('#tasks button').first().click();assert((await p.locator('#tasks').textContent()).includes('Practice'));await p.locator('button[type=submit]').click();assert.equal(await p.locator('#tasks li').count(),1);apps.push('M14 add/remove and plain-text rendering');
  await open(15);await p.locator('#count').click();await p.locator('#count').click();await text('Count: 2');await p.locator('#stop').click();await p.locator('#count').click();await text('Count: 2');await p.locator('#once').click();await text('Welcome shown once');await p.locator('#message').evaluate(n=>n.textContent='Already seen');await p.locator('#once').click();await text('Already seen');apps.push('M15 cleanup and once');
  await open(16);await p.locator('#add').click();await p.locator('#add').click();await p.locator('#items span').first().click();await text('Removed: 1');assert.equal(await p.locator('#items li').count(),1);await p.locator('#add').click();await p.locator('#items span').last().click();await text('Removed: 3');apps.push('M16 delegation to later-added nested content');
  for(const n of [18,20,21]){await open(n);for(const v of ['2','1']){await p.locator('#quantity').fill(v);await p.locator('button[type=submit]').click()}await text('Orders: 2. Total: ₱75');for(const v of ['','abc','0','-1','1.5']){await p.locator('#quantity').fill(v);await p.locator('button[type=submit]').click();await text('Enter a positive whole quantity.');assert.equal(await p.locator('#orders li').count(),2)}await p.reload();await text('Orders: 0. Total: ₱0');apps.push(`M${n} integration, invalid input, repeated submission and reload`)}
  // Narrow-screen and enlarged-text layout checks retain intentional source-panel scrolling.
  const responsive=[];
  for(const size of [{width:390,height:844},{width:1280,height:720}]){
   await p.setViewportSize(size);
   for(const n of [1,8,14,20]){
    await p.goto(pathToFileURL(path.join(root,`presentations/EDP_M${String(n).padStart(2,'0')}.html`)).href);
    if(size.width===1280)await p.keyboard.press('+');
    const count=await p.locator('.slide').count();
    let wide=0;
    for(let i=0;i<count;i++){if(i)await p.keyboard.press('ArrowRight');if(await p.locator('.slide:not([hidden])').evaluate(s=>s.scrollWidth>s.clientWidth+2))wide++}
    responsive.push({module:n,width:size.width,horizontalOverflow:wide});
   }
  }
  assert.equal(errors.length,0,errors.join('\n'));
  const result={decks:report,apps,responsive,pageErrors:errors};
  fs.writeFileSync(path.join(review,'checks.json'),JSON.stringify(result,null,2));
  console.log(JSON.stringify({decks:report.length,slides:report.reduce((s,d)=>s+d.slides,0),apps:apps.length,horizontalOverflows:report.reduce((s,d)=>s+d.horizontalOverflow.length,0),responsiveOverflows:responsive.reduce((s,d)=>s+d.horizontalOverflow,0),pageErrors:errors}));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
