"""Use current React Native module notes as the source for M06–M21 decks and examples."""
from pathlib import Path
import re,json,shutil,hashlib
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'instructor/continuation-2026-11-24';OUT.mkdir(parents=True,exist_ok=True)
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s.strip()+'\n',encoding='utf-8')
def backup(p):
    dst=OUT/'previous'/p.relative_to(ROOT)
    if p.exists() and not dst.exists():dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dst)
def section(s,heading):
    match=re.search(r'^'+re.escape(heading)+r'[^\n]*\n',s,re.M)
    if not match:return ''
    rest=s[match.end():];depth=len(heading)-len(heading.lstrip('#'))
    stop=re.search(r'^#{1,'+str(depth)+r'} ',rest,re.M)
    return rest[:stop.start() if stop else len(rest)].strip()
def marked(s,label):
    match=re.search(r'\*\*'+re.escape(label)+r'[^*]*\*\*\s*([^\n]+)',s)
    return match[1].strip() if match else ''
def table(s):
    return s.strip().splitlines() if s.lstrip().startswith('|') else []
records=[];sync=[]
for n in range(6,22):
    sid=f'{n:02}';p=ROOT/f'modules/ADET_M{sid}.md';md=p.read_text(encoding='utf-8-sig')
    fixed=md.replace('No. Only a network failure rejects; check `response.ok`.','No. An HTTP 404 still fulfills the promise; check `response.ok`. Network failures and cancellation can reject it.')
    fixed=fixed.replace('`fetch` rejects only on a network failure; check `response.ok` (M07).','An HTTP error response can still fulfill `fetch`; check `response.ok`. Network failures and cancellation can reject it (M07).')
    if fixed!=md:backup(p);write(p,fixed);md=fixed
    blocks=re.findall(r'```tsx\n([\s\S]*?)```',md)
    sources=[]
    if blocks:
        for i,block in enumerate(blocks):
            name='App.tsx' if i==0 else 'CameraExtension.tsx'
            target=ROOT/f'examples/M{sid}/{name}'
            if not target.exists() or target.read_text(encoding='utf-8-sig').strip()!=block.strip():
                backup(target);write(target,block);sync.append(str(target.relative_to(ROOT)))
            sources.append(str(target.relative_to(ROOT)).replace('\\','/'))
    title=re.sub(r'^# ADET M\d+\s*[·:]\s*','',md.splitlines()[0])
    a=section(md,'## A.');b=section(md,'## B.');c=section(md,'## C.');d=section(md,'## D.')
    # Heading fragments need their complete source line for the section helper.
    def letter(letter):
        heading=re.search(r'^## '+letter+r'\.[^\n]*',md,re.M)
        return section(md,heading[0]) if heading else ''
    a,b,c,d=[letter(x) for x in 'ABCD']
    concept=re.search(r'\| Concept[^\n]*\n[\s\S]*?(?=\n\s*\n)',b)
    if n==20:concept=re.search(r'\| Defense habit[^\n]*\n[\s\S]*?(?=\n\s*\n)',b)
    text_diagram=re.search(r'```text\n([\s\S]*?)```',b)
    tables=re.findall(r'(?:^\|[^\n]*\n?)+',b,re.M)
    trace_table=tables[1] if len(tables)>1 else ''
    plain=section(b,'### In plain words')
    plain=plain.split('\n\n|')[0].strip()
    mistakes=section(b,'### Common mistakes')
    hook=re.search(r'\*\*([^*]+)\*\*',a)
    targets=marked(a,'Learning targets:')
    flow=marked(a,'Trace:').split('. Explain')[0].strip()
    qa=[]
    if n==20:
        q=section(md,'## C. Applied quiz')
        # Use exact complete heading instead of a fragment.
        q=section(md,'## C. Applied quiz · 20 items')
        questions=re.findall(r'^\d+\. (.+)$',q.split('**Answer key')[0],re.M)
        answers=re.findall(r'^\d+\. (.+)$',q.split('**Answer key')[1] if '**Answer key' in q else '',re.M)
        qa=list(zip(questions,answers));assert len(qa)==20,(n,len(qa))
    elif '### 10-item quiz' in d:
        q=section(d,'### 10-item quiz')
        questions=re.findall(r'^\d+\. (.+)$',q.split('**Answer key')[0],re.M)
        answers=re.findall(r'^\d+\. (.+)$',q.split('**Answer key')[1] if '**Answer key' in q else '',re.M)
        qa=list(zip(questions,answers));assert len(qa)==10,(n,len(qa))
    activity=''
    if not qa:
        heading=re.search(r'^### (?:One individual coding activity|Individual activity)[^\n]*',d,re.M)
        if heading:activity=section(d,heading[0]).split('\n\n|')[0].strip()
    modes={}
    for mode in [1,2,3]:
        m=re.search(r'\*\*Mode '+str(mode)+r'[^*]*\*\*\s*([\s\S]*?)(?=\n\n\*\*Mode |\n\n\||\n\nGuided|\Z)',d)
        if m:modes[str(mode)]=m[0].strip()
    source_code=blocks[0].strip() if blocks else ''
    functions=re.findall(r'(?:async )?function (\w+)',source_code)
    needles={6:['const visibleTasks','function saveDraft','function toggleDone'],7:['async function load','async function addSample','async function request'],8:['async function callApi','function toggleServer','async function request'],9:['async function saveDraft','async function restoreDraft'],10:['function TaskCount','useQuery(','useMutation('],11:['async function runAction','function runAction','useState'],12:['function practiceCamera','async function takePhoto'],13:['async function scheduleReminder','scheduleNotificationAsync'],14:['async function handoff','function handoff'],15:['function playCue','useAudioPlayer'],16:['async function getSuggestion','async function request'],17:['function isValidTitle','testCases'],18:['async function callApi','async function request'],19:['function checkTitle','testCases'],21:['function toggleStep','steps.map']} .get(n,[])
    lines=source_code.splitlines();excerpts=[]
    for needle in needles:
        pos=next((i for i,line in enumerate(lines) if needle in line),None)
        if pos is not None:
            excerpts.append({'start':pos+1,'text':'\n'.join(lines[pos:pos+13])})
    if source_code and not excerpts:excerpts=[{'start':1,'text':'\n'.join(lines[:13])}]
    install=re.search(r'\*\*Install first[^\n]*(?:\n\n```powershell\n[\s\S]*?```)?',c)
    prep=re.search(r'^### Before next meeting[^\n]*\n([\s\S]*)',md,re.M)
    project_table=''
    if n==21:
        announce=section(md,'## Announcement');tables2=re.findall(r'(?:^\|[^\n]*\n?)+',announce,re.M);project_table=tables2[0] if tables2 else ''
    record={'n':n,'title':title,'period':'Midterm' if n<=11 else 'Pre-final' if n<=18 else 'Finals','hook':hook[1] if hook else title,'targets':targets,'flow':flow,'plain':plain,'conceptTable':concept[0] if concept else '', 'textDiagram':text_diagram[1].strip() if text_diagram else '', 'traceTable':trace_table,'misconception':marked(b,'Misconception:'),'mistakes':mistakes,'analogy':marked(c,'Analogy.'),'useCase':marked(c,'Use case:'),'install':install[0] if install else '', 'expected':marked(c,'Expected behavior.'),'practice':marked(c,'Ungraded practice.'),'breakdown':marked(c,'Breakdown.'),'troubleshooting':marked(c,'Troubleshooting.'),'sources':sources,'excerpts':excerpts,'qa':qa,'activity':activity,'modes':modes,'prep':prep[1].strip() if prep else '', 'projectTable':project_table,'essays':section(md,'## D. Defense essays · two responses') if n==20 else '', 'instructor':section(md,'### Instructor notes'),'wrap':marked(d,'Wrap-up.'),'references':re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',md)}
    records.append(record)

# Keep the current assessment key aligned with the questions actually taught.
key=ROOT/'instructor/ANSWER_KEY.md';backup(key)
parts=['# Current ADET instructor answer keys\n\nM00–M05: use [OPENER_ANSWER_KEY.md](OPENER_ANSWER_KEY.md). M06–M21 below match the updated React Native module notes and the continuation decks. Revised 24 November 2026.']
for d in records:
    body='\n'.join(f'{i}. {a}' for i,(q,a) in enumerate(d['qa'],1)) if d['qa'] else d['activity']+'\n\nReference behavior: '+d['expected']+'\n\nUse the 4/2/2/2 rubric in the module. Accept equivalent independent solutions.'
    if d['n']==20:body+='\n\n'+d['essays']
    parts.append(f'## M{d["n"]:02} · {d["title"]}\n\n{body}')
write(key,'\n\n'.join(parts))

write(OUT/'lesson-data.json',json.dumps(records,ensure_ascii=False,indent=2))
write(OUT/'source-sync.json',json.dumps({'examples_synchronized':sync,'notes_authoritative':'modules/ADET_M06.md through ADET_M21.md','old_files_preserved':'previous/','correction':'M07 and M20 clarify that HTTP error responses can fulfill fetch; cancellation can also reject.'},ensure_ascii=False,indent=2))
print(json.dumps({'modules':len(records),'updated_examples':len(sync),'quizzes':sum(bool(d['qa']) for d in records),'M21_example_exists':(ROOT/'examples/M21/App.tsx').exists()}))
