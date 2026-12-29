// One catalogue of programs and sprints. The old groups are navigation only.
// The original public IDs still identify every case, decision and work item.
const dateLabel=value=>value?new Intl.DateTimeFormat('en-GB',{
 day:'numeric',month:'short',year:'numeric',timeZone:'UTC'
}).format(new Date(value)):'';
function periodLabel(start,end){
 if(!start)return 'Planned';
 if(!end||start.slice(0,10)===end.slice(0,10))return dateLabel(start);
 const from=dateLabel(start).split(' '),to=dateLabel(end).split(' ');
 if(from[2]===to[2]){
  from.pop();
  if(from[1]===to[1])from.pop();
 }
 return from.join(' ')+' – '+to.join(' ');
}
const recentFirst=(a,b)=>(b.start||'').localeCompare(a.start||'')||
 (b.end||b.as_of||'').localeCompare(a.end||a.as_of||'');
const archivePrograms=new Map([...library.programs,...library.history].map(p=>[p.id,p]));
const archiveSprints=new Map();
const archiveOwners=new Map();
const noteTitles=new Map(library.reports);
function registerSprint(s,program){
 const key=s.run===undefined?s.id:scopeOf(s);
 const item={...s,program,key,period:s.start?periodLabel(s.start,s.stopped_at||s.end||s.as_of):'Planned sprint'};
 if(s.tickets)item.groups=groupsByRun.get(s);
 archiveSprints.set(key,item);
 for(const id of s.decisions||[])archiveOwners.set('decision/'+id,item);
 for(const id of s.cases||[])archiveOwners.set('case/'+id,item);
 for(const path of s.notes||[])archiveOwners.set(path,item);
}
for(const p of library.history)for(const s of p.sprints)registerSprint(s,p);
for(const r of library.runs)registerSprint(r,programsById.get(r.program));
const programArchive=p=>'#archive/program/'+p.id;
const sprintArchive=s=>'#archive/sprint/'+(s.key||scopeOf(s));
const sprintsOf=p=>[...archiveSprints.values()].filter(s=>s.program===p).sort(recentFirst);
const statusName=p=>({active:'Active',paused:'Paused',stopped:'Stopped',planned:'Planned',archived:'Archived'}[p.status]||'Archived');
const programBadge=p=>'<span class="program-badge '+(p.status||'archived')+'">'+statusName(p)+'</span>';
const nLabel=(n,name)=>n.toLocaleString('en-US')+' '+name+(n===1?'':'s');
const blockedRuns=[...archiveSprints.values()].filter(s=>s.status==='blocked').sort(recentFirst);
const blockedLink=()=>blockedRuns.length?link('Blocked runs ('+blockedRuns.length+')','#archive?kind=Blocked&browse=1'):'';
const blockLabel=s=>s.blocker==='model-guardrails'?'Blocked by model guardrails':'Blocked';
function runBadge(s){
 if(s.status!=='blocked')return '';
 return '<span class="run-blocked">'+blockLabel(s)+'</span>';
}
function stopDetails(s){
 if(s.status!=='blocked')return '';
 const at=s.stopped_at||s.end;
 const time=at?dateLabel(at)+' at '+at.slice(11,19)+' UTC':'';
 return '<p class="stop-details">'+esc(s.run||s.key)+' · Stopped '+esc(time)+
  (s.withdrawal?' · Withdrawal '+commitLink(s.withdrawal):'')+'</p>';
}
function archiveTrail(id){
 const s=archiveOwners.get(id);
 return link('Research archive','#archive')+(s?' '+link(s.program.title,programArchive(s.program))+' '+link(s.title,sprintArchive(s)):'');
}
function programResources(p){
 return '<div class="resource-links">'+Object.entries(p.notes||{}).map(([name,path])=>
  link(name,fileUrl(path))).join('')+'</div>';
}
function reportInfo(path,s){
 return {href:archiveNav.reports[path]?reportUrl(path):fileUrl(path),
  title:s?.reportTitles?.[path]||archiveNav.reports[path]?.title||noteTitles.get(path)||path.split('/').pop()};
}
function reportLink(path,s){
 const report=reportInfo(path,s);
 return link(report.title,report.href);
}
// Both sets were featured in the original graph. Keep the hand-picked
// direction readers with the sprint that introduced each one.
function featuredDirections(s){
 const rows=[...archivedDirections,...activeDirections]
  .filter(([id])=>archiveOwners.get('decision/'+id)===s);
 if(!rows.length)return '';
 return '<details class="assignment featured-directions"><summary>Featured directions ('+rows.length+')</summary>'+
  rows.map(([id,question])=>'<a class="claim-neighbor" href="'+esc(directionHref(id))+'">'+
   esc(question||directionTitle(id))+' →</a>').join('')+'</details>';
}
function sprintLinks(s){
 const links=Object.entries(s.links||{}).map(([name,path])=>
  link(name,path.startsWith('#')?path:fileUrl(path)));
 if(s.run!==undefined){
  links.push(link('Sprint brief',fileUrl(s.brief)));
  if(s.program.claims&&Object.keys(s.program.claims).length)links.push(link('Proof paths','#proof-paths/'+s.program.id));
 }
 const reports=s.reports||[];
 const final=reports.find(x=>x.endsWith('-closeout.md'));
 if(final)links.unshift(reportLink(final,s));
 if(!s.tickets)links.push(...reports.map(path=>reportLink(path,s)));
 else if(reports.length)links.push(link('All reports ('+reports.length+')',sprintArchive(s)+'/reports'));
 return '<div class="resource-links">'+links.join('')+'</div>';
}
function archiveTopics(){
 area.innerHTML='<p class="crumb">'+archiveTrail('case/a1.1')+' '+link('Search all cases','#cases')+'</p>'+
  '<h1>Historical directions and sources</h1><div class="archive-directions">'+
  Object.entries(meta.families).map(([key,title])=>{
   const featured=(meta.hi[key]||[]).map(id=>byId[id]);
   const count=meta.entries.filter(e=>e.f===key).length;
   return '<section class="archive-direction"><h3><a href="'+archiveDirectionHref(key)+'">'+
    esc(title)+'<small>'+nLabel(count,'case')+'</small></a></h3>'+
    '<ul class="map-nodes">'+featured.map(mapNode).join('')+'</ul></section>';
  }).join('')+'</div><p>'+link(familyName('')+' ('+meta.entries.filter(e=>!e.f).length+')',archiveDirectionHref(''))+'</p>';
}
function programCard(p){
 const series=sprintsOf(p);
 const period=periodLabel(series.at(-1)?.start,series[0]?.stopped_at||series[0]?.as_of||series[0]?.end);
 const first=series.length>3?[...series.slice(0,2),series.at(-1)]:series;
 return '<section class="archive-card"><div class="section-meta">'+programBadge(p)+
  '<span>'+period+'</span></div><h2>'+link(p.title,programArchive(p))+'</h2>'+
  (p.question?'<p>'+esc(p.question)+'</p>':'')+
  '<ul>'+first.map(s=>'<li>'+link(s.title,sprintArchive(s))+runBadge(s)+'</li>').join('')+'</ul>'+
  '<a class="more-link" href="'+programArchive(p)+'">View '+nLabel(series.length,'sprint')+' →</a></section>';
}
function sprintList(p){
 return '<h2 class="section-title">Sprints</h2><div class="archive-list">'+sprintsOf(p).map(s=>
  '<section><div class="section-meta">'+s.period+runBadge(s)+'</div><div><h3>'+link(s.title,sprintArchive(s))+'</h3>'+
  (s.summary?'<p>'+esc(s.summary)+'</p>':'')+
  (s.tickets?'<p class="sub">'+nLabel(s.tickets.filter(t=>t.state==='done').length,'return')+' · '+
    nLabel(s.reports.length,'report')+'</p>':'')+'</div>'+
  '<a class="more-link" href="'+sprintArchive(s)+'">Browse →</a></section>').join('')+'</div>';
}
function archiveHome(page='',key=''){
 if(page==='topics'){archiveTopics();return}
 const reports=key.endsWith('/reports');
 if(reports)key=key.slice(0,-8);
 const sprint=page==='sprint'?archiveSprints.get(key):null;
 const p=sprint?.program||archivePrograms.get(key);
 if(page&&(!p||(page==='sprint'&&!sprint))){
  area.innerHTML='<p>'+link('Research archive','#archive')+'</p><h1>Archive entry unavailable</h1>';return;
 }
 const header=p?'<p class="crumb">'+link('Research archive','#archive')+
  (sprint?' '+link(p.title,programArchive(p)):'')+(reports?' '+link(sprint.title,sprintArchive(sprint)):'')+'</p>'+
  '<div class="section-meta">'+programBadge(p)+(sprint?runBadge(sprint)+'<span>'+sprint.period+'</span>':'')+
  (p.sprints?'<span>Retrospective grouping</span>':'')+'</div>'+
  '<h1>'+esc(reports?'Sprint reports':sprint?.title||p.title)+'</h1>'+
  (sprint?stopDetails(sprint):'')+
  (reports?'<p>'+esc(sprint.title)+'</p>':sprint?(sprint.summary?'<p>'+esc(sprint.summary)+'</p>':'')+
  progressLine(sprint)+sprintLinks(sprint)+featuredDirections(sprint):(p.question?'<p>'+esc(p.question)+'</p>':'')+programResources(p)):
  '<div class="program-intro"><div><h1>Research archive</h1>'+
  '<p>Browse completed and ongoing work, including failed attempts, corrections and independent reviews.</p></div></div>';
 let browse='';
 if(!p){
  const all=[...archivePrograms.values()].sort((a,b)=>recentFirst(sprintsOf(a)[0]||{},sprintsOf(b)[0]||{}));
  const shelf=(name,items)=>items.length?'<h2 class="section-title">'+name+'</h2><div class="atlas-grid">'+items.map(programCard).join('')+'</div>':'';
  browse='<div class="resource-links">'+link('Historical directions and sources','#archive/topics')+
   link('Search cases','#cases')+link('Archived proof paths','#proof-history')+
   link('Sensor example','#sensor')+blockedLink()+'</div>'+
   shelf('Archived programs',all.filter(x=>statusName(x)==='Archived'))+
   shelf('Stopped programs',all.filter(x=>x.status==='stopped'))+
   shelf('Research programs',all.filter(x=>statusName(x)!=='Archived'&&x.status!=='stopped'));
 }else if(!sprint)browse=sprintList(p);
 else if(!reports&&sprint.tickets)browse=investigationGrid(sprint.groups);
 else if(!reports&&sprint.status==='blocked'){
  area.innerHTML='<div class="archive-page">'+header+'</div>';
  return;
 }
 const name=reports?'reports':sprint?'this sprint':p?'this program':'all programs';
 area.innerHTML='<div class="archive-page">'+header+
  '<div class="archive-tools"><input type="search" id="treeq" aria-label="Search '+name+'" placeholder="Search '+name+' by question, finding or evidence…">'+
  '<button type="button" id="browse-records" aria-expanded="false" aria-controls="treehits">Browse records</button></div>'+
  '<div id="treehits" hidden></div><div id="sprint-shelf">'+browse+'</div></div>';
 archiveIndex(p,sprint,reports);
}

// Each result appears once in a search, even if a catalogue family has evidence
// from more than one sprint. Filtering never changes the scope of a verdict.
function archiveIndex(program,sprint,reportsOnly){
 const scopes=sprint?[sprint]:program?sprintsOf(program):[...archiveSprints.values()];
 const allowed=new Set(scopes);
 const familyIds=new Set(scopes.flatMap(s=>s.families||[]));
 const rows=[];
 const normal=x=>String(x).toLowerCase().replace(/[-‐‑–_]/g,' ');
 function add(kind,title,href,label,status,fields,s){
  const scope=s?[s.program.title,s.program.id,s.title,s.key]:[];
  const nullResult=status==='failure'||label.startsWith('Inconclusive')?'null results':'';
  rows.push({kind,title,href,label,status,text:normal([title,label,status,nullResult,...scope,...fields].join(' '))});
 }
 if(!reportsOnly){
  if(!sprint)for(const s of blockedRuns){
   if(allowed.has(s))add('Blocked',s.title,sprintArchive(s),blockLabel(s)+' · '+s.key,
    'barrier',[s.summary,s.blocker,s.stopped_at||s.end],s);
  }
  const returned=workRows.filter(t=>allowed.has(archiveSprints.get(scopeOf(t.scope)))&&
   (t.state==='done'||t.outcome||t.state==='parked'));
  for(const t of returned.sort((a,b)=>(b.published||'').localeCompare(a.published||''))){
   add('Findings',labelOf(t),workHref(t),statusOf(t)+' · '+t.scope.run+' · '+t.family,
    outcomeStyles[t.warning||t.outcome]||'park',
    [t.key,t.description,t.question,t.summary,t.test,t.outcome,t.obligation,t.premises,t.gap,
     t.review?.pin?.revision,t.prior,t.significance,t.subjects,t.evidence,t.edges],
    archiveSprints.get(scopeOf(t.scope)));
  }
  const sensor=archiveSprints.get('report-comparison');
  if(allowed.has(sensor))add('Decisions','What does it cost to learn the question later?','#sensor','Interactive sensor example','record',
   ['four reports','one sixth','finite decision comparison'],sensor);
  for(const e of [...treeModel.entries].reverse()){
   const s=archiveOwners.get('decision/'+e.id);
   if(allowed.has(s))add('Decisions',e.title,'#decision/'+e.id,recordLabel(e)+' · '+s.title,e.status,
    [e.id,e.reason,e.evidence,e.relates],s);
  }
  for(const e of meta.entries){
   const s=archiveOwners.get('case/'+e.id);
   if(allowed.has(s))add('Cases',e.short||e.title,'#case/'+e.id,names[e.status]+' · '+e.origin,e.status,
    [e.id,e.title,e.caption,e.note,e.origin,e.src,e.proofs,familyName(e.f)],s);
  }
 }
 for(const s of scopes){
  const paths=reportsOnly?s.reports||[]:s.notes||s.reports||[];
  const sorted=[...paths].sort((a,b)=>{
   const stamp=p=>p.split('/').pop().match(/^\d{4}-\d\d-\d\d(?:-\d{6})?/)?.[0]||'';
   return stamp(b).localeCompare(stamp(a));
  });
  for(const path of sorted){
   const report=reportInfo(path,s);
   const date=path.split('/').pop().match(/^\d{4}-\d\d-\d\d/);
   add('Reports',report.title,report.href,[date?dateLabel(date[0]):'',s.run||s.title].filter(Boolean).join(' · '),'record',[path],s);
  }
 }
 if(!reportsOnly)for(const i of [...familyIds].sort((a,b)=>a-b)){
  const [name,path,members]=library.catalogue[i], [page,fragment]=path.split('#');
  add('Catalogue',name,fileUrl(page)+'#'+fragment,'Result catalogue · '+fragment.slice(7),'record',members);
 }
 const input=$('treeq'),hits=$('treehits'),shelf=$('sprint-shelf'),browse=$('browse-records');
 const kinds=['All',...new Set(rows.map(r=>r.kind))];
 const iterations=sprint?.id==='iterations'?[...new Set(sprint.cases.map(i=>i.split('.')[0].slice(1)))]:[];
 const path=location.hash.split('?')[0];
 const state=new URLSearchParams(location.hash.split('?')[1]);
 let kind=kinds.includes(state.get('kind'))?state.get('kind'):'All';
 let iteration=iterations.includes(state.get('iteration'))?state.get('iteration'):'';
 input.value=state.get('q')||'';
 let show=state.has('browse')||Boolean(input.value)||kind!=='All'||!!iteration;
 const always=!shelf.innerHTML;
 function controls(values,group,caption){
  return '<div role="group" class="record-filters" aria-label="'+caption+'">'+values.map(v=>
   '<button type="button" data-'+group+'="'+v+'"'+(group==='iteration'&&v?' aria-label="Iteration '+v+'"':'')+'>'+(v||'All iterations')+'</button>').join('')+'</div>';
 }
 hits.innerHTML=(kinds.length>2?controls(kinds,'kind','Record type'):'')+
  (iterations.length?controls(['',...iterations],'iteration','Iteration number'):'')+
  '<p id="archive-count" role="status" class="sub"></p><ul class="record-list" id="archive-rows"></ul>'+
  '<button type="button" id="archive-more">Show more</button>';
 const list=$('archive-rows'),more=$('archive-more');
 let matches=[],offset=0;
 function append(){
  const next=matches.slice(offset,offset+40),fragment=document.createDocumentFragment();
  for(const e of next){
   const li=document.createElement('li');
   li.innerHTML=graphNode(e);
   fragment.append(li);
  }
  offset+=next.length;
  typesetProse(fragment);
  list.append(fragment);more.hidden=offset>=matches.length;
 }
 function refresh(update=true){
  const q=normal(input.value.trim());
  hits.hidden=!(always||show||q);
  shelf.hidden=!hits.hidden;
  browse.hidden=always&&!q&&!iteration&&kind==='All';
  browse.textContent=hits.hidden?'Browse records':always?'Clear filters':'Back to overview';
  browse.setAttribute('aria-expanded',String(!hits.hidden));
  if(update){
   const params=new URLSearchParams();
   if(q)params.set('q',input.value);
   if(kind!=='All')params.set('kind',kind);
   if(iteration)params.set('iteration',iteration);
   if(show&&!always)params.set('browse','1');
   history.replaceState(null,'',path+(params.size?'?'+params:''));
  }
  if(hits.hidden)return;
  for(const el of hits.querySelectorAll('[data-kind]'))el.setAttribute('aria-pressed',String(kind===el.dataset.kind));
  for(const el of hits.querySelectorAll('[data-iteration]'))el.setAttribute('aria-pressed',String(iteration===el.dataset.iteration));
  matches=rows.filter(e=>(kind==='All'||e.kind===kind)&&(!iteration||e.href.startsWith('#case/a'+iteration+'.'))&&(!q||e.text.includes(q)));
  $('archive-count').textContent=(iteration?'Iteration '+iteration+' · ':'')+nLabel(matches.length,'record')+(matches.length?'':' · Try a different search or filter.');
  offset=0;list.replaceChildren();append();
 }
 hits.onclick=e=>{
  const {kind:filter,iteration:number}=e.target.dataset;
  if(filter!==undefined){kind=filter;iteration=''}
  else if(number!==undefined){kind=number?'Cases':'All';iteration=number}
  else return;
  show=true;refresh();
 };
 more.onclick=append;
 browse.onclick=()=>{show=hits.hidden;input.value='';kind='All';iteration='';refresh()};
 input.oninput=()=>refresh();
 refresh(false);
}
