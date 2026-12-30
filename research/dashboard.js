// Wrapped navigation changes height with the viewport and browser zoom.
const atlasNav=document.querySelector('body>nav[aria-label="Atlas navigation"]');
function measureNavigation(){
 document.documentElement.style.setProperty('--atlas-nav-height',atlasNav.offsetHeight+'px');
}
measureNavigation();
new ResizeObserver(measureNavigation).observe(atlasNav);
function markPage(view){
 const tab={work:'tree',investigation:'tree','proof-history':'proof-paths',
  earlier:'archive',evidence:'archive',decision:'archive',doc:'archive',direction:'archive',
  case:'archive',cases:'archive',sensor:'archive'}[view]||view.split('?')[0];
 for(const a of atlasNav.querySelectorAll('a[href^="#"]')){
  if(a.hash==='#'+tab)a.setAttribute('aria-current','page');
  else a.removeAttribute('aria-current');
 }
 const title=area.querySelector('h1')?.textContent;
 document.title=title?title+' · Research atlas':'Research atlas';
}

// The program selection belongs to the graph and proof paths. The full ledger
// remains available to archive searches, bookmarks and cross-program citations.
const programsById=new Map(library.programs.map(p=>[p.id,p]));
const workByKey=new Map();
const branchById=new Map();
const outcomeStyles={stale:'barrier',unpinned:'park',mismatch:'failure',conditional:'barrier',confirmed:'proved',refuted:'failure',blocked:'barrier',inconclusive:'park',known:'record',candidate:'record'};
const outcomeNames={stale:'Source changed · reassess',unpinned:'Revision unavailable',mismatch:'Scope mismatch',conditional:'Conditional',confirmed:'Independent confirmation',refuted:'Refuted',blocked:'Blocked',inconclusive:'Inconclusive',known:'Known result',candidate:'Candidate',active:'In progress',expired:'Lease expired',open:'Assigned question',parked:'Parked',planned:'Planned',done:'Returned'};
const sourceUrl=path=>library.prefix+path.split('/').map(encodeURIComponent).join('/');
const fileUrl=path=>Object.hasOwn(library.earlier,path)?'#earlier/'+encodeURIComponent(path):sourceUrl(path);
for(const path of Object.keys(library.earlier)){
 evidenceRoutes.set(library.revision+':'+path,fileUrl(path));
}
function earlierUI(id,part){
 let path,reference;
 try{
  path=decodeURIComponent(id);
  reference=part&&decodeURIComponent(part);
 }catch{area.textContent='Invalid earlier work link.';return}
 if(!Object.hasOwn(library.earlier,path)){area.textContent='Earlier work unavailable in this snapshot.';return}
 const revision=library.revision;
 const related=library.highlights.filter(item=>Object.values(item.files).includes(path));
 const back=related.length===1?link(related[0].title,'#highlights/'+related[0].id):
  related.length?link('Research highlights','#highlights'):'';
 const crumb='<p class="crumb">'+(back?back+' ':'')+
  link('Research graph','#tree')+'</p>';
 markdownUI(library.earlier[path],{path,revision,route:fileUrl(path)},reference,crumb,path);
}
const workHref=t=>'#work/'+t.key;
const statusOf=t=>outcomeNames[t.warning||t.outcome||t.state]||t.outcome||t.state;
const labelOf=t=>t.label||t.summary||t.description;
function commitLink(id,url){
 const external=!url&&Object.keys(library.externalCommits).find(full=>full.startsWith(id));
 const revision=external||id;
 const dest=url||(external?'https://github.com/'+library.externalCommits[external]+'/commit/'+external:gitUrl(id));
 return '<a class="commit-id" href="'+esc(dest)+'" title="'+esc(revision)+
  '" aria-label="GitHub commit '+esc(revision)+'">'+esc(revision.slice(0,9))+'</a>';
}
function snapshotLinks(revision,source){
 const ref=revision==='main'?link('main',repoWeb+'/tree/main'):commitLink(revision);
 return ref+(source?' · '+link('View on GitHub',source):'');
}
// Only link plain prose. Preserve URLs, filenames, math and numeric constants.
function prose(value,href){
 const text=String(value??'');
 const part=s=>href&&s?link(s,href):esc(s);
 const tokens=/https:\/\/github\.com\/[\w.-]+\/[\w.-]+\/commit\/([a-f0-9]{7,40})(?=$|[\s,;:.)])|https?:\/\/\S+|\$\$[\s\S]*?\$\$|\$[^$]*\$|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|(?<![\w/])([a-f0-9]{40}|[a-f0-9]{7,12})(?![\w/]|\.\w)/gi;
 let html='',start=0;
 for(const match of text.matchAll(tokens)){
  const id=(match[1]||match[2])?.toLowerCase();
  if(!id||(!match[1]&&(!/[0-9]/.test(id)||!/[a-f]/.test(id))))continue;
  html+=part(text.slice(start,match.index))+commitLink(id,match[1]&&match[0]);
  start=match.index+match[0].length;
 }
 return html+part(text.slice(start));
}
// Run after Markdown has resolved its links, before KaTeX. Never touch the
// original source, code blocks, equations or the destinations of citations.
function linkMarkdownCommits(element){
 const walker=document.createTreeWalker(element,NodeFilter.SHOW_TEXT);
 const nodes=[];
 for(let node;node=walker.nextNode();){
  if(/[a-f0-9]{7}/i.test(node.data)&&!node.parentElement.closest('pre,[data-tex]'))nodes.push(node);
 }
 for(const node of nodes){
  const parent=node.parentElement,anchor=parent.closest('a');
  if(anchor){
   const match=anchor.href.match(/^https:\/\/github\.com\/[\w.-]+\/[\w.-]+\/commit\/([a-f0-9]{7,40})$/i);
   if(match&&[match[1],anchor.href].includes(anchor.textContent)){
    anchor.title=match[1];anchor.textContent=match[1].slice(0,9);
    anchor.classList.add('commit-id');
   }
   continue;
  }
  if(parent.closest('code')&&!/^[a-f0-9]{7,12}$|^[a-f0-9]{40}$/i.test(node.data))continue;
  const html=prose(node.data);
  if(!html.includes('class="commit-id"'))continue;
  const fragment=document.createElement('template');
  fragment.innerHTML=html;
  node.replaceWith(fragment.content);
 }
}
// Commit links must be siblings of the card's main link, never nested anchors.
function nodeCard(css,href,label,heading,body){
 const attrs=' class="'+esc(css)+'"';
 const target=' href="'+esc(href)+'"';
 if(!body.includes('class="commit-id"'))return '<a'+attrs+target+'>'+heading+body+'</a>';
 return '<div'+attrs+'><a class="card-target"'+target+' aria-label="'+esc(label)+'">'+
  heading+'</a>'+body+'</div>';
}
const scopeOf=r=>r.run||r.program+'/'+r.sprint;
const workRows=library.runs.flatMap(r=>r.tickets.map(t=>{
 workByKey.set(t.key,t);
 t.scope=r;
 return t;
}));
const relationPairs=t=>t.edges.map(edge=>{
 const i=edge.indexOf('=');
 return [edge.slice(0,i),workByKey.get(edge.slice(i+1))];
}).filter(([,target])=>target);
function workNode(t){
 return {title:labelOf(t),label:t.family+' · '+statusOf(t),href:workHref(t),
         status:outcomeStyles[t.warning||t.outcome]||(t.state==='parked'?'park':'open')};
}
function graphNode(e){
 if(!e.href)return programRecord(e);
 return nodeCard('map-node '+e.status,e.href,e.title,'<small>'+esc(e.label)+'</small>',
  '<span class="node-title">'+prose(e.title)+'</span>');
}
function runGroups(run){
 const groups=new Map();
 for(const role of run.roles){
  const tickets=run.tickets.filter(t=>t.family===role);
  if(!tickets.length)continue;
  const title=Object.keys(run.groups).find(k=>run.groups[k].includes(role))||'Investigations';
  const key=scopeOf(run)+'/'+role;
  const current=tickets.find(t=>t.state==='active')||tickets.findLast(t=>t.state!=='parked')||tickets.at(-1);
  const sources=new Map();
  for(const t of tickets){
   for(const [name,path] of Object.entries(t.basis)){
    sources.set(path,{title:name,href:fileUrl(path),label:'Earlier work',status:'record'});
   }
   for(const [,other] of relationPairs(t))sources.set(other.key,workNode(other));
  }
  const branch={key,role,run,tickets,current,title:run.directions[role]||role,description:current.description,active:current.state==='active',
   href:'#investigation/'+key,sources:[...sources.values()]};
  branchById.set(key,branch);
  if(!groups.has(title))groups.set(title,[]);
  groups.get(title).push(branch);
 }
 return [...groups].map(([title,branches])=>({title,branches}));
}
const groupsByRun=new Map(library.runs.map(r=>[r,runGroups(r)]));
function selectedProgram(){
 const id=new URLSearchParams(location.search).get('program');
 return programsById.has(id)?id:'';
}
const updatedAt=(run={})=>run.stopped_at||run.updated||run.as_of||run.start||'';
function currentRuns(p){
 const runs=library.runs.filter(r=>r.program===p.id&&r.run)
  .sort((a,b)=>updatedAt(b).localeCompare(updatedAt(a))||recentFirst(a,b));
 const live=runs.filter(r=>r.status==='accepting'||r.status==='draining');
 return live.length?live:runs.slice(0,1);
}
function programPicker(selected,programs){
 return '<label class="program-pick">Program<select id="research-program"><option value="">All programs</option>'+
  programs.map(p=>'<option value="'+esc(p.id)+'"'+(p.id===selected?' selected':'')+'>'+esc(p.title)+'</option>').join('')+
  '</select></label>';
}
function wirePicker(view='tree'){
 $('research-program').onchange=event=>{
  const id=event.target.value;
  // Bookmarks made before program IDs were part of the hash used ?program=.
  const url=new URL(location.href);
  url.searchParams.delete('program');
  history.replaceState(null,'',url);
  const next='#'+view+(id?'/'+id:'');
  if(location.hash===next)route();
  else location.hash=next;
 };
}
function legacyTreeHref(id,key){
 const branch=branchById.get(key);
 if(branch&&branch.run.program===id)return branch.href;
 return programsById.has(id)?'#tree/'+id:'#tree';
}
function graphHeader(programs,p){
 const map=library.local?gitUrl(library.revision,'programs/README.md'):sourceUrl('programs/README.md');
 return '<div class="program-intro"><h1>Research graph</h1>'+programPicker(p?.id,programs)+'</div>'+
  '<div class="program-tools"><div class="resource-links">'+(library.programMap?link('How the programs connect',map):'')+
  link('Earlier work','#archive')+blockedLink()+'</div></div>';
}
function progressLine(run,includeLink=false){
 const final=run.reports?.find(x=>x.endsWith('-closeout.md'));
 return run.progress&&final?'<p class="progress-note">'+prose(run.progress)+
  (includeLink?' '+link('Final review',fileUrl(final)):'')+'</p>':'';
}
function focusCard(p,runs){
 const href='#tree/'+p.id;
 const groups=runs.flatMap(run=>groupsByRun.get(run));
 const branches=groups.flatMap(g=>g.branches).sort((a,b)=>Number(b.active)-Number(a.active)||
  (b.current.published||'').localeCompare(a.current.published||''));
 const done=runs.flatMap(run=>run.tickets).filter(t=>t.state==='done');
 const checks=done.filter(t=>t.review?.pin).length;
 const totals=nLabel(done.length,'return')+' · '+nLabel(checks,'review');
 const objective=p.question||(runs.length===1?runs[0].title:'');
 const sprints=runs.length&&(p.question||runs.length>1)?'<div class="resource-links">'+
  runs.map(run=>link(run.title,sprintArchive(run))).join('')+'</div>':'';
 const work=branches.slice(0,5).map(b=>{
  const t=b.current;
  const style=outcomeStyles[t.warning||t.outcome]||'open';
  return '<li><a class="map-node quick-branch '+style+'" href="'+esc(b.href)+'">'+
   '<span>'+esc(b.title)+'</span><small>'+esc(statusOf(t))+'</small></a></li>';
 });
 return '<section class="map-group focus-card"><div class="section-meta">'+programBadge(p)+runs.map(runBadge).join('')+
  '<span>'+dateLabel(updatedAt(runs[0]))+'</span></div><a class="map-heading" href="'+href+'">'+
  '<h2>'+esc(p.title)+'</h2><span class="map-arrow" aria-hidden="true">→</span>'+
  (objective?'<p class="map-objective">'+esc(objective)+'</p>':'')+'</a>'+sprints+
  runs.map(run=>progressLine(run,true)).join('')+
  '<div class="card-stats"><strong>Recent investigations</strong><span>'+totals+'</span></div>'+
  '<ul class="map-nodes">'+work.join('')+'</ul><div class="resource-links">'+
  link('All '+branches.length+' investigations →',href)+link('Proof paths','#proof-paths/'+p.id)+
  link('Sprint history',programArchive(p))+'</div></section>';
}
function investigationGrid(groups){
 function branch(b){
  const shown=b.tickets.filter(t=>t.state!=='parked').reverse();
  const recent=[b.current,...shown.filter(t=>t!==b.current)].slice(0,5).map(workNode);
  const heading='<h3>'+esc(b.title)+
   (b.run?' <small class="staffed">'+esc(b.role)+(b.active?' · In progress':'')+'</small>':'')+'</h3>';
  return '<section class="map-group">'+nodeCard('map-heading',b.href,b.title,heading,
   '<span aria-hidden="true" class="map-arrow">→</span><p class="map-objective">'+prose(b.description)+'</p>')+
   '<ul class="map-nodes">'+recent.map(e=>'<li>'+graphNode(e)+'</li>').join('')+'</ul>'+
   '<a href="'+esc(b.href)+'" class="more-link">All '+nLabel(b.tickets.length,'record')+' and sources →</a></section>';
 }
 return '<div class="atlas-grid branch-grid">'+groups.flatMap(g=>g.branches).map(branch).join('')+'</div>';
}
function researchTree(id){
 const programs=library.programs.filter(p=>['active','paused','stopped'].includes(p.status));
 const runs=new Map(programs.map(p=>[p,currentRuns(p)]));
 const latest=p=>updatedAt(runs.get(p)[0]);
 programs.sort((a,b)=>Number(b.status==='active')-Number(a.status==='active')||
  latest(b).localeCompare(latest(a)));
 const selected=id||selectedProgram();
 const p=programs.find(x=>x.id===selected);
 if(!p&&programsById.has(selected)){archiveHome('program',selected);return}
 function programRun(run){
  const s=archiveSprints.get(run.run);
  return '<section><h3>'+link(run.title,sprintArchive(run))+'</h3>'+
   '<div class="section-meta">'+runBadge(run)+'<span>'+s.period+'</span></div>'+
   stopDetails(s)+progressLine(run)+sprintLinks(s)+investigationGrid(groupsByRun.get(run))+'</section>';
 }
 function programView(){
  const current=runs.get(p);
  const earlier=sprintsOf(p).filter(s=>s.run&&!current.some(run=>run.run===s.run));
  return '<section class="program-set"><div class="section-meta">'+programBadge(p)+
   link('Sprint history',programArchive(p))+'</div><h2>'+esc(p.title)+'</h2>'+
   (p.question?'<p class="progress-note">'+esc(p.question)+'</p>':'')+
   current.map(programRun).join('')+
   (earlier.length?'<h3>Earlier sprints</h3><div class="resource-links">'+
    earlier.map(s=>link(s.title,sprintArchive(s))).join('')+'</div>':'')+'</section>';
 }
 area.innerHTML='<div class="portfolio">'+graphHeader(programs,p)+
  (p?programView():programs.length?
   '<div class="focus-grid">'+programs.map(x=>focusCard(x,runs.get(x))).join('')+'</div>':
   '<p>No programs to show. '+link('Browse the archive','#archive')+'</p>')+'</div>';
 wirePicker();
}
function fullAssignment(t){
 if(t.question===t.description)return '';
 return '<details class="assignment"><summary>Full assignment</summary><p>'+prose(t.displayQuestion||t.question)+'</p></details>';
}
function investigation(key){
 const b=branchById.get(key);
 if(!b){area.textContent='Unknown investigation.';return}
 area.innerHTML='<p class="crumb">'+link('Research graph','#tree')+' '+link(b.run.title,sprintArchive(b.run))+' '+link('Sprint brief',fileUrl(b.run.brief))+'</p>'+
  runBadge(b.run)+
  '<h1>'+esc(b.title)+' · '+esc(b.role)+'</h1><p>'+prose(b.description)+'</p>'+
  fullAssignment(b.current)+
  '<h2>Investigations and findings</h2><div id="investigation-work"></div>'+
  (b.sources.length?'<details class="assignment"><summary>Earlier work ('+b.sources.length+')</summary>'+
   '<ul class="record-list">'+b.sources.map(node=>'<li>'+graphNode(node)+'</li>').join('')+'</ul></details>':'');
 workList($('investigation-work'),b.tickets);
}
function evidenceFiles(paths,href){
 if(!paths.length)return '';
 // Use leaf names unless two files need a directory to distinguish them.
 const names=paths.map(path=>path.split('/').pop());
 const rows=paths.map((path,i)=>{
  const name=names.indexOf(names[i])===names.lastIndexOf(names[i])?names[i]:path;
  return '<li><a href="'+esc(href(path))+'" title="'+esc(path)+'">'+esc(name)+'</a></li>';
 });
 const list=items=>'<ul class="evidence-files">'+items.join('')+'</ul>';
 return list(rows.slice(0,6))+(rows.length>6?'<details><summary>Show '+(rows.length-6)+
  ' more</summary>'+list(rows.slice(6))+'</details>':'');
}
function workSources(t){
 const pin=t.review?.pin;
 const paths=Object.entries(t.basis).map(([title,path])=>link(title,fileUrl(path)));
 const claim=programsById.get(t.scope.program).claims[t.obligation];
 return '<aside class="work-sources">'+
  (t.obligation?'<h2>Proof path</h2>'+link(claim?.question||t.obligation,claimHref(t.scope.program,t.obligation)):'')+
  (pin?'<h2>Reviewed sources</h2><p>Revision '+commitLink(pin.revision)+'</p>'+
    evidenceFiles(Object.keys(pin.files),path=>gitUrl(pin.revision,path)):'')+
  (t.evidence?.length?'<h2>Evidence ('+t.evidence.length+')</h2>'+evidenceFiles(t.evidence,fileUrl):'')+
  '<h2>Background</h2><ul class="evidence-files">'+[link('Sprint brief',fileUrl(t.scope.brief)),...paths]
   .map(a=>'<li>'+a+'</li>').join('')+'</ul></aside>';
}
function workDetail(key){
 const t=workByKey.get(key);
 if(!t){area.textContent='Unknown result.';return}
 const related=relationPairs(t).map(([rel,x])=>'<p>'+esc(rel)+' · '+prose(labelOf(x),workHref(x))+'</p>');
 const later=workRows.filter(x=>relationPairs(x).some(([,target])=>target===t));
 const freeze=t.review?.freeze;
 const section=(name,text)=>text?'<h2>'+name+'</h2><p>'+prose(text)+'</p>':'';
 const stamp=t.published?'<time datetime="'+esc(t.published)+'" title="'+esc(t.published)+'">'+dateLabel(t.published)+'</time>':'';
 area.innerHTML='<div class="work-item"><p class="crumb">'+link('Research graph','#tree')+' '+link('Sprint archive',sprintArchive(t.scope))+' '+
  link(t.scope.title+' · '+t.family,'#investigation/'+scopeOf(t.scope)+'/'+t.family)+'</p>'+
  '<div class="section-meta">'+esc(key)+stamp+runBadge(t.scope)+'<span class="claim-status">'+esc(statusOf(t))+'</span></div>'+
  '<h1>'+prose(t.description)+'</h1>'+
  (t.warning?'<p class="review-warning">'+esc(statusOf(t))+' · Original verdict · '+esc(outcomeNames[t.outcome]||t.outcome)+'</p>':'')+
  '<div class="work-layout"><div class="work-text">'+
  (t.summary?'<p class="work-summary">'+prose(t.summary)+'</p>':'')+
  section('Significance',t.significance)+section('Assumptions',t.premises)+
  section('Remaining test',t.gap)+section('Prior work',t.prior)+
  (freeze?'<h2>Independent review</h2><p>First test recorded '+esc(freeze.at)+'</p><p>'+prose(freeze.test)+'</p>'+
   section('Prior exposure',freeze.exposure):'')+
  fullAssignment(t)+(t.test?'<details class="assignment"><summary>Assigned test</summary><p>'+prose(t.test)+'</p></details>':'')+
  '</div>'+workSources(t)+'</div>'+
  (related.length?'<h2>Related work</h2>'+related.join(''):'')+
  (later.length?'<h2>Later investigations and reviews</h2>'+later.map(x=>graphNode(workNode(x))).join(''):'')+'</div>';
}

function researchHighlights(id){
 const all=library.highlights;
 const href=h=>'#highlights/'+h.id;
 function status(h){
  if(!h.paper)return '<span class="hl-status">Evidence only</span>';
  const caption=h.draft==='attribution'?'Attribution pending':h.draft?'Provisional draft':'Preprint available';
  return '<a class="hl-paper'+(h.draft?' hl-draft':'')+'" href="'+esc(library.local?sourceUrl(h.paper):h.paper)+
   '" target="_blank" rel="noopener" aria-label="'+esc(caption+' · PDF of '+h.title)+'">'+caption+' ↗</a>';
 }
 const title=h=>'<h3>'+link(h.title,href(h))+'</h3>';
 const star='<span class="hl-star" role="img" aria-label="Especially significant" title="Especially significant">★</span>';
 const field=h=>'<span class="hl-field">'+(h.featured||h.starred?star+' ':'')+esc(h.field)+'</span>';
 const summary=h=>'<p>'+prose(h.result)+'</p>';
 const intro='<p class="crumb">'+link('All research highlights','#highlights')+'</p>';
 function card(h){
  return '<article class="hl-card'+(h.featured?' hl-feature':'')+'">'+field(h)+title(h)+summary(h)+
   '<div class="hl-actions">'+link('Evidence and scope →',href(h))+status(h)+'</div></article>';
 }
 if(!id){
  const featured=all.filter(h=>h.featured).length;
  const countPapers=items=>new Set(items.filter(h=>h.paper).map(h=>h.paper)).size;
  const available=countPapers(all.filter(h=>!h.draft));
  const drafts=countPapers(all.filter(h=>h.draft));
  area.innerHTML='<div class="highlights"><header><h1>Research highlights</h1>'+
   '<p>Featured results address a published question or establish a broad theorem. Each highlight links to an independent internal check and its limits. “Preprint available” means the manuscript also has an attribution review. Priority remains open.</p>'+
   '<div class="hl-counts"><span>'+all.length+' findings</span><span>'+featured+' featured</span>'+
   '<span>'+available+' preprints available</span>'+(drafts?'<span>'+drafts+(drafts===1?' draft':' drafts')+' under review</span>':'')+
   '<span><span class="hl-star" aria-hidden="true">★</span> Especially significant</span></div></header>'+
   '<h2>Featured results</h2><div class="hl-grid">'+all.map(card).join('')+'</div></div>';
  return;
 }
 const h=all.find(item=>item.id===id);
 if(!h){area.innerHTML=intro+'<h1>Highlight unavailable in this snapshot</h1>';return}
 const related=all.filter(item=>h.paper&&item.paper===h.paper&&item!==h);
 const files=Object.entries(h.files);
 const notes=files.filter(([,path])=>path.endsWith('.md'));
 const code=files.filter(([,path])=>!path.endsWith('.md'));
 function list(items){
  return '<ul>'+items.map(([name,path])=>'<li>'+link(name,fileUrl(path))+'</li>').join('')+'</ul>';
 }
 function section(label,body){
  return '<section><h2>'+esc(label)+'</h2><p>'+prose(body)+'</p></section>';
 }
 area.innerHTML='<div class="highlights hl-detail">'+intro+
  '<header><span class="hl-status">'+(h.featured?'Featured result':'Research highlight')+' · </span>'+field(h)+'<h1>'+esc(h.title)+'</h1>'+summary(h)+'</header>'+
  '<div class="hl-columns"><div>'+section('Why it matters',h.importance)+section('Scope and limits',h.scope)+
  section('What was checked',h.review)+section('Prior work',h.priority)+
  section(h.draft?'Before finalizing':h.paper?'Before circulation':'Before drafting',h.next)+'</div>'+
  '<aside><article><div class="hl-actions">'+status(h)+'</div>'+
  (related.length?'<h2>In the same paper</h2><ul>'+related.map(item=>'<li>'+link(item.title,href(item))+'</li>').join('')+'</ul>':'')+
  (h.question?'<h2>Published question</h2>'+link(...h.question):'')+
  '<h2>Research record</h2>'+list(notes)+(h.ticket?link('Review and linked work →','#work/'+h.ticket):
   link('Trace in the research graph →','#decision/'+h.decision))+
  (code.length?'<h2>Supporting code</h2>'+list(code):'')+'</article></aside></div></div>';
}
