const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../..'),ts=require(path.join(root,'offline-lab/starter/node_modules/typescript'));
function load(n,names,functions){
 const file=path.join(root,`examples/M${String(n).padStart(2,'0')}/App.tsx`),src=fs.readFileSync(file,'utf8');
 const ast=ts.createSourceFile(file,src,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);
 const selected=ast.statements.filter(s=>ts.isTypeAliasDeclaration(s)||ts.isInterfaceDeclaration(s)||ts.isFunctionDeclaration(s)&&functions.includes(s.name?.text)||ts.isVariableStatement(s)&&s.declarationList.declarations.some(d=>names.includes(d.name.getText(ast))));
 const code=selected.map(s=>s.getText(ast)).join('\n')+'\n'+functions.map(x=>`globalThis.${x}=${x};`).join('\n');
 const js=ts.transpileModule(code,{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.CommonJS}}).outputText;
 const context=vm.createContext({process:{env:{}},fetch:()=>{throw Error('A real network call is outside this practice-model check.')}});
 vm.runInContext(js,context);return context;
}
(async()=>{const results=[];
 for(const n of [7,8,10,16,18]){
  const x=load(n,['API_URL','practiceTasks','practiceNextId','practiceServerUp'],['request','setPracticeServerUp']);
  let r=await x.request('/tasks');assert.equal(r.status,200);assert.equal((await r.json()).length,0);
  r=await x.request('/tasks',{method:'POST',body:JSON.stringify({title:'   '})});assert.equal(r.status,422);
  r=await x.request('/tasks',{method:'POST',body:JSON.stringify({title:'Library'})});assert.equal(r.status,201);const task=await r.json();assert.equal(typeof task.id,'string');
  r=await x.request('/tasks');assert.equal((await r.json()).length,1);
  r=await x.request('/tasks/'+task.id,{method:'PATCH',body:JSON.stringify({done:true})});assert.equal(r.status,200);
  r=await x.request('/tasks');assert.equal((await r.json())[0].done,true);
  r=await x.request('/tasks/missing');assert.equal(r.status,404);
  r=await x.request('/tasks/'+task.id,{method:'DELETE'});assert.equal(r.status,204);
  r=await x.request('/tasks');assert.equal((await r.json()).length,0);
  x.setPracticeServerUp(false);await assert.rejects(x.request('/tasks'));
  x.setPracticeServerUp(true);r=await x.request('/tasks');assert.equal(r.status,200);
  if(n===16){r=await x.request('/suggest');assert.equal(typeof(await r.json()).tip,'string')}
  results.push({module:n,checks:['empty list','blank title rejected','create/read/update/delete','missing record','server-down rejection','recovery'],scope:'in-app practice model only'});
 }
 const x=load(17,[],['isValidTitle']);
 assert.equal(x.isValidTitle('   '),false);assert.equal(x.isValidTitle('Book'),true);assert.equal(x.isValidTitle('x'.repeat(80)),true);assert.equal(x.isValidTitle('x'.repeat(81)),false);
 results.push({module:17,checks:['blank','normal','80 accepted','81 rejected']});
 fs.writeFileSync(path.join(__dirname,'practice-model-checks.json'),JSON.stringify({passed:true,results,notTested:['native UI','physical devices','real API/database','native permissions']},null,2));
 console.log(JSON.stringify({passed:true,practiceModels:5,boundaryValidator:true}));
})().catch(e=>{console.error(e);process.exit(1)});
