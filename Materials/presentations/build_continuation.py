"""Create the missing native-focused HTML decks, preserving M00–M05."""
from pathlib import Path
from html import escape
import re,json,base64,subprocess,shutil
ROOT=Path(__file__).resolve().parents[1];HERE=ROOT/'presentations';OUT=ROOT/'instructor/continuation-2026-11-24'
records=json.loads((OUT/'lesson-data.json').read_text(encoding='utf-8'))
runtime=OUT/'deck-runtime';runtime.mkdir(exist_ok=True)
EDP=ROOT.parent/'EDP'
for src,name in [(EDP/'presentations/visual-build/deck-shell.html','shell.html'),(EDP/'instructor/authoring/reference-skills/lesson-slide-deck/scripts/build_deck.py','build_deck.py')]:
    if src.exists():shutil.copy2(src,runtime/name)
    else:assert (runtime/name).exists(),f'Missing local deck runtime: {name}'
def esc(s):return escape(str(s),quote=True)
def inline(s):
    saved=[]
    def keep(m):saved.append(m[1]);return '@@CODE'+str(len(saved)-1)+'@@'
    s=re.sub(r'`([^`]+)`',keep,s)
    s=esc(s);s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<a href="'+(m[2] if m[2].startswith('http') else '../modules/'+m[2])+'">'+m[1]+'</a>',s)
    return re.sub(r'@@CODE(\d+)@@',lambda m:'<code>'+esc(saved[int(m[1])])+'</code>',s)
def prose(s):return ''.join('<p>'+inline(p)+'</p>' for p in s.split('\n\n') if p.strip() and not p.startswith(('```','|')))
def rows(s):
    return [[c.strip() for c in re.split(r'\|(?=(?:[^`]*`[^`]*`)*[^`]*$)',line.strip().strip('|'))] for line in s.splitlines() if line.strip().startswith('|')]
def table(rs):
    return '<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+inline(x)+'</th>' for x in rs[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+inline(x)+'</td>' for x in row)+'</tr>' for row in rs[2:])+'</tbody></table></div>'
def code(s,name='App.tsx · complete file',lang='tsx',source=''):
    return '<div class="code" data-lang="'+lang+'" data-name="'+esc(name)+'"'+(' data-source="'+esc(source)+'"' if source else '')+'><pre>'+esc(s.rstrip())+'</pre></div>'
def excerpt(d,index):
    if not d['excerpts']:return '<pre class="trace">'+esc(d['flow'])+'</pre>'
    x=d['excerpts'][index%len(d['excerpts'])]
    text=x['text'].replace('.toLowerCase().includes(','.toLowerCase()\n      .includes(')
    return '<div class="excerpt"><header>Explanation excerpt · line '+str(x['start'])+'</header><pre>'+esc(text)+'</pre></div>'
manifest=[]
preserved={}
import hashlib
for n in range(6):
    p=HERE/f'ADET_M{n:02}_slides.html';text=p.read_text(encoding='utf-8')
    preserved[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
    manifest.append({'module':n,'file':p.name,'title':re.sub('<[^>]+>','',re.search(r'<title>(.*?)</title>',text,re.S)[1]),'slides':len(re.findall(r'<section\s+class=["\']s["\']',text)),'status':'existing opener preserved'})

for d in records:
    n=d['n'];sid=f'{n:02}';slides=[]
    def add(kind,title,body):slides.append('<section class="s"><div class="eb">'+esc(kind)+'</div><h2>'+esc(title)+'</h2>'+body+'</section>')
    image=base64.b64encode((HERE/f'assets/continuation/m{sid}-source.png').read_bytes()).decode()
    slides.append('<section class="s"><div class="eb">ADET · Module '+sid+' · '+d['period']+'</div><div class="hero"><div><h1>'+esc(d['title'])+'</h1><p>'+inline(d['hook'])+'</p><p class="caption">React Native · Expo · TypeScript</p></div><figure><div class="image-frame"><img alt="Source excerpt for ADET module '+sid+'" src="data:image/png;base64,'+image+'"></div><figcaption>Actual lesson source, enlarged for reading. This is not a device-test screenshot.</figcaption></figure></div></section>')
    add('Lesson preview','What you will be able to explain','<p>'+inline(d['targets'])+'</p><pre class="trace">'+esc(d['flow'])+'</pre>')
    if n==20:
        add('Defense warm-up','A decision needs visible evidence',prose(d['plain']))
    else:
        commands='npx tsc --noEmit\nnpx expo start --offline'
        add('Setup','Run the React Native checkpoint','<div class="g2"><div><p>Copy <code>examples/M'+sid+'/App.tsx</code> into your separate prepared project.</p>'+code(commands,'Prepared lab commands','sh')+'</div><div>'+prose(d['install'].replace('```powershell','').replace('```',''))+'<p class="caption">The prepared starter needs its dependencies already installed. Metro transpiles; run the type check separately.</p><p class="caption">A compatible native client and a successful local smoke test are still required.</p></div></div>')
    concepts=rows(d['conceptTable'])
    for i in range(2,len(concepts),2):
        group=concepts[i:i+2]
        title=' and '.join(x[0].split(' / ')[0] for x in group)
        left=''.join('<div class="concept"><h3>'+inline(x[0])+'</h3><p>'+inline(x[1])+'</p>'+('<p class="caption">Watch for: '+inline(x[2])+'</p>' if len(x)>2 else '')+'</div>' for x in group)
        add('Main lesson',title,'<div class="lesson-row"><div class="lesson-copy">'+left+'</div>'+excerpt(d,(i-2)//2)+'</div>')
    if d['traceTable']:
        add('Predict then trace','Follow the values in order',table(rows(d['traceTable'])))
    if d['textDiagram']:
        add('Visual guide','Trace one flow before running','<pre class="trace">'+esc(d['textDiagram'])+'</pre><p class="caption">This is a lesson model of the expected flow, not a recorded device result.</p>')
    if d['misconception'] or d['mistakes']:
        mistakes=[x[2:] for x in d['mistakes'].splitlines() if x.startswith('- ')]
        add('Misconception and repair','Common mistakes to recognize',('<p>'+inline(d['misconception'])+'</p>' if d['misconception'] else '')+'<ul>'+''.join('<li>'+inline(x)+'</li>' for x in mistakes)+'</ul>')
    if d['analogy'] or d['useCase']:
        add('Everyday connection','A situation you can explain','<div class="g2"><div>'+prose(d['analogy'])+'</div><div>'+prose(d['useCase'])+'<p class="caption">Connect each part of the analogy to the code. Keep the technical names when explaining.</p></div></div>')
    if d['sources']:
        src=d['sources'][0];full=(ROOT/src).read_text(encoding='utf-8')
        add('Complete program','The full App.tsx checkpoint','<div class="row">'+code(full,'App.tsx · complete file','tsx',src)+'<div>'+prose(d['breakdown'])+'<p><a href="../'+src+'">Open the source file</a></p><p class="caption">The full file scrolls. Explanation excerpts are not standalone programs.</p></div></div>')
    if n==12:
        add('Optional device extension','Real camera after permission','<div class="g2"><div><p>The core lesson uses a practice camera. A real-camera route needs the package and a supported native device.</p>'+code('npx expo install expo-image-picker','Prepare online','sh')+'<p class="caption">Test allow, deny and cancel. Physical camera behavior has not been recorded here.</p></div><div><p><a href="../examples/M12/CameraExtension.tsx">Complete optional CameraExtension.tsx</a></p><p>Copy it as App.tsx only in the separate, prepared camera project. Keep the text-only report path available.</p></div></div>')
    if d['expected']:
        add('Expected checkpoint','What to look for and what to change','<div class="g2"><div><h3>Expected behavior</h3>'+prose(d['expected'])+'</div><div><h3>Ungraded practice</h3>'+prose(d['practice'])+'</div></div><p class="caption">These are expected lesson results. Native-device behavior remains to be tested.</p>')
    if d['projectTable']:
        pr=rows(d['projectTable'])
        for i in range(2,len(pr),2):add('Solo mini-capstone',f'Project ideas {i-1}–{min(i,len(pr)-2)}',table([pr[0],pr[1],*pr[i:i+2]]))
    add('Recap','Explain the flow in your own words','<p>'+inline(d['wrap'] or d['targets'])+'</p><p><a href="../modules/ADET_M'+sid+'.md">Full module notes</a> · <a href="../offline-lab/SMOKE-TEST.md">Native/lab smoke test</a></p>')
    if d['qa']:
        for i in range(0,len(d['qa']),4):
            add('Individual assessment',f'Questions {i+1}–{min(i+4,len(d["qa"]))}','<ol class="assessment" start="'+str(i+1)+'">'+''.join('<li>'+inline(q)+'</li>' for q,a in d['qa'][i:i+4])+'</ol>')
        if n==20:
            essay_questions=re.findall(r'^\d+\. (.+)$',d['essays'],re.M)[:2]
            for i,prompt in enumerate(essay_questions,1):add('Defense essay',f'Essay {i}',prose(prompt)+'<p class="caption">5 points: ordered trace 2, justified choice 1, reproducible test/evidence 1, clear project-specific explanation 1.</p>')
        for i in range(0,len(d['qa']),4):
            add('Instructor answer key',f'Answers {i+1}–{min(i+4,len(d["qa"]))}','<ol class="answers" start="'+str(i+1)+'">'+''.join('<li>'+inline(a)+'</li>' for q,a in d['qa'][i:i+4])+'</ol>')
    else:
        add('Individual activity','Your independent change',prose(d['activity']))
        if d['modes']:
            add('Choose one delivery mode','Lab or prepared personal laptop',prose(d['modes']['1'])+'<details class="source-notes"><summary>Prepared personal laptop route</summary>'+prose(d['modes']['2'])+'</details>')
            add('Equal-point written alternative','Trace the same concept on paper',prose(d['modes']['3']))
        elif n==21:
            add('Project rehearsal','Bring runnable work and evidence','<ul><li>Rehearse clean launch, valid save/reload, invalid input and failure recovery.</li><li>Explain one personal change and one honest limitation.</li><li>Include client/API setup, example configuration without secrets, and data/schema steps.</li><li>A substitute for the whole capstone is an instructor decision. Confirm it before the date.</li></ul>')
        add('Assessment rubric','How the activity is checked',table([['Evidence','Points'],['---','---'],['Working core / correct independent written trace','4'],['Meaningful edge or failure case and response','2'],['Explain data flow and your own change','2'],['Reproducible setup and readable evidence','2']])+'<p class="caption">One selected assessment mode is graded. Guided practice remains ungraded.'+(' This is the readiness rehearsal; the instructor supplies the actual capstone rubric separately.' if n==21 else '')+'</p>')
    next_d=next((x for x in records if x['n']==n+1),None)
    if next_d and next_d['prep']:
        prep=next_d['prep'];commands=re.search(r'```powershell\n([\s\S]*?)```',prep)
        add('Before next coding meeting',f'Prepare your laptop for M{n+1:02}','<div class="row">'+code(commands[1] if commands else '',f'M{n+1:02} preparation commands','sh')+'<div>'+prose(re.sub(r'```[\s\S]*?```','',prep))+'</div></div>')
    else:
        add('Next meeting','Keep a reproducible working version','<p>'+('Bring the personal project, M20 essays, setup instructions, success/failure evidence and one explainable change for the M21 readiness meeting.' if n==20 else 'Confirm the next meeting and submission date with your instructor. Keep your source, package manifest, lockfile and exact commands together.')+'</p><p class="caption">No physical-device result is claimed by a type check or a browser slide check.</p><p><a href="index.html">All ADET decks</a> · <a href="../instructor/CONTINUATION_VALIDATION.md">Validation scope</a></p>')
    fragments=OUT/f'm{sid}-slides.html';write=lambda p,s:p.write_text(s,encoding='utf-8');write(fragments,'\n'.join(slides))
    output=HERE/f'ADET_M{sid}_slides.html'
    result=subprocess.run(['python',str(runtime/'build_deck.py'),'--slides',str(fragments),'--theme',str(HERE/'continuation-theme.css'),'--title',f'ADET M{sid}: {d["title"]}','--shell',str(runtime/'shell.html'),'--out',str(output)],capture_output=True,encoding='utf-8')
    assert result.returncode==0,result.stderr
    manifest.append({'module':n,'file':output.name,'title':d['title'],'slides':len(slides),'status':'updated React Native continuation','source':f'modules/ADET_M{sid}.md'})

for name,digest in preserved.items():assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
(OUT/'opener-preservation.json').write_text(json.dumps(preserved,indent=2),encoding='utf-8')
(HERE/'deck-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
theme=(HERE/'continuation-theme.css').read_text(encoding='utf-8')
index='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ADET: React Native lessons M00–M21</title><style>'+theme+'body{margin:0;padding:35px;font-family:"Segoe UI",sans-serif;background:var(--bg);color:var(--tx)}main{max-width:1200px;margin:auto}li{margin:20px 0}a{font-size:28px}</style></head><body><main><h1>Application development with React Native</h1><p>All 22 lessons, M00–M21. Updated React Native, Expo and TypeScript notes control the continuation. Opening-module lesson content is retained.</p><p>Every deck includes a lesson flow diagram and related meme image moments in the discussion. Ctrl + / - / 0 or Ctrl + wheel changes text size. Press ? for shortcuts.</p><p>Phone/emulator, native-package and classroom-network checks remain separate from these slide and type checks.</p><ol start="0">'
index+=''.join('<li><a href="'+x['file']+'">M'+str(x['module']).zfill(2)+' · '+esc(x['title'].split(' · ',1)[-1] if x['module']<=5 else x['title'])+'</a></li>' for x in manifest)
index+='</ol><p><a href="../modules/README.md">All module notes</a> · <a href="../examples/README.md">Current example setup</a></p></main></body></html>'
(HERE/'index.html').write_text(index,encoding='utf-8')
subprocess.run(['python',str(HERE/'add_meme_visuals.py'),'--course','ADET'],check=True)
print(json.dumps({'existing_decks_preserved':6,'new_decks':16,'total_decks':len(manifest),'new_slide_counts':{x['module']:x['slides'] for x in manifest if x['module']>=6}}))
