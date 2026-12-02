const {chromium}=require('C:/Users/Someone/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process'),{pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'../..'),out=path.join(root,'presentations/assets/learning');fs.mkdirSync(out,{recursive:true});
const data=JSON.parse(fs.readFileSync(path.join(root,'instructor/authoring/current-course.json'),'utf8'));
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 try{
  const p=await browser.newPage({viewport:{width:1040,height:760},deviceScaleFactor:1});
  for(const d of data){
   const sid=String(d.n).padStart(2,'0');
   const code=fs.readFileSync(path.join(root,d.example),'utf8').trim().split('\n').slice(0,8).join('\n');
   await p.setContent(`<html><head><style>body{margin:0;background:#182437;color:#f2f5fa;padding:30px;font:30px/1.5 'Segoe UI',sans-serif}h1{font-size:30px;margin:0 0 20px;font-weight:600}pre{font:30px/1.55 Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere;margin:0;background:#152133;padding:25px;border:1px solid #5b7190}</style></head><body><h1>${esc(path.basename(d.example))}: source excerpt</h1><pre>${esc(code)}</pre></body></html>`);
   await p.locator('body').screenshot({path:path.join(out,`m${sid}-source.png`)});
   if(d.fixture){
    await p.goto(pathToFileURL(path.join(root,d.html)).href);
    await p.addStyleTag({content:`html,body{background:#111a27!important;color:#f2f5fa!important}body{font:30px/1.5 'Segoe UI',sans-serif!important;max-width:960px!important;margin:25px auto!important}h1{font-size:34px!important;color:#f2f5fa!important}button,input{font:28px 'Segoe UI'!important;padding:10px!important;background:#24344a!important;color:#f2f5fa!important;border:1px solid #5b7190!important}p,li,label{font-size:30px!important}`});
    if(d.n===10){await p.locator('#increase').click();await p.locator('#increase').click()}
    if(d.n===11){await p.locator('#quantity').fill('3');await p.locator('button[type=submit]').click()}
    if(d.n===12)await p.locator('#label').click();
    if(d.n===13){await p.locator('#score').fill('75');await p.locator('button').click()}
    if(d.n===14){for(const t of ['Read the lesson','Practice JavaScript']){await p.locator('#title').fill(t);await p.locator('button[type=submit]').click()}}
    if(d.n===15){await p.locator('#count').click();await p.locator('#count').click();await p.locator('#stop').click()}
    if(d.n===16){await p.locator('#add').click();await p.locator('#add').click();await p.locator('#items span').first().click()}
    if([18,20,21].includes(d.n)){for(const t of ['2','1']){await p.locator('#quantity').fill(t);await p.locator('button[type=submit]').click()}}
    await p.locator('body').screenshot({path:path.join(out,`m${sid}-observed.png`)});
   }else{
    const file=d.ext==='ts'?`examples/basics/dist/m${sid}.js`:d.example;
    const output=execFileSync(process.execPath,[path.join(root,file)],{encoding:'utf8'}).trim();
    await p.setContent(`<html><head><style>body{margin:0;background:#182437;color:#f2f5fa;padding:30px;font:30px/1.5 'Segoe UI',sans-serif}h1{font-size:30px;margin:0 0 20px;font-weight:600}pre{font:34px/1.6 Consolas,monospace;margin:0;padding:25px;background:#152133;border-left:5px solid #a3c5ff;white-space:pre-wrap}</style></head><body><h1>Observed output: M${sid}</h1><pre>${esc(output)}</pre></body></html>`);
    await p.locator('body').screenshot({path:path.join(out,`m${sid}-observed.png`)});
   }
  }
  console.log('Captured 42 original images: real source excerpts and observed program/browser results.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
