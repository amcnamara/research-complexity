// Wrapped navigation changes height with the viewport and browser zoom.
const atlasNav=document.querySelector('body>nav[aria-label="Atlas navigation"]');
function measureNavigation(){
 document.documentElement.style.setProperty('--atlas-nav-height',atlasNav.offsetHeight+'px');
}
measureNavigation();
new ResizeObserver(measureNavigation).observe(atlasNav);
function markPage(view){
 const tab={connections:'tree',work:'tree',investigation:'tree','proof-history':'proof-paths',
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
 const github=library.local?gitUrl(revision,path):sourceUrl(path);
 const related=library.highlights.filter(item=>Object.values(item.files).includes(path));
 const back=related.length===1?link(related[0].title,'#highlights/'+related[0].id):
  related.length?link('Research highlights','#highlights'):'';
 const crumb='<p class="crumb">'+(back?back+' ':'')+
  link('Research graph','#tree')+' '+link('Linked results','#connections')+' '+
  link('View on GitHub',github)+'</p>';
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
function nodeCard(css,key,href,label,heading,body){
 const attrs=' class="'+esc(css)+'"'+(key?' data-node="'+esc(key)+'"':'');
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
function workNode(t,side='right'){
 return {id:side+'-'+t.key,title:labelOf(t),label:t.family+' · '+statusOf(t),href:workHref(t),
         status:outcomeStyles[t.warning||t.outcome]||(t.state==='parked'?'park':'open')};
}
function graphNode(e){
 if(!e.href)return programRecord(e);
 return nodeCard('map-node '+e.status,e.id,e.href,e.title,'<small>'+esc(e.label)+'</small>',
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
    sources.set(path,{id:'source-'+path,title:name,href:fileUrl(path),label:'Earlier work',status:'record'});
   }
   for(const [,other] of relationPairs(t))sources.set(other.key,workNode(other,'left'));
  }
  const branch={key,role,run,tickets,current,title:run.directions[role]||role,description:current.description,active:current.state==='active',
   href:'#investigation/'+key,sources:[...sources.values()],rows:tickets.map(t=>workNode(t))};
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
function currentRuns(p){
 const runs=library.runs.filter(r=>r.program===p.id).sort(recentFirst);
 const live=runs.filter(r=>r.status==='accepting'||r.status==='draining');
 return live.length?live:runs.filter(r=>r.run).slice(0,1);
}
function programPicker(selected,programs=library.programs,caption='All programs'){
 return '<label class="program-pick">Program<select id="research-program"><option value="">'+esc(caption)+'</option>'+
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
  location.hash=view+(id?'/'+id:'');
 };
}
function graphPrograms(){
 return library.programs.filter(p=>p.status==='active'||p.status==='paused').sort((a,b)=>
  Number(b.status==='active')-Number(a.status==='active')||
  (currentRuns(b)[0]?.as_of||'').localeCompare(currentRuns(a)[0]?.as_of||''));
}
const claimHref=(program,id)=>'#proof-paths/'+program+'/'+id;
function programPaths(program,id){
 const selected=programsById.has(program)?program:selectedProgram();
 const programs=library.programs.filter(p=>!selected||p.id===selected);
 function row(p,c){
  const related=workRows.filter(t=>t.scope.program===p.id&&t.obligation===c.id);
  const inputs=c.inputs.map(k=>link(k,claimHref(p.id,k)));
  const href=fileUrl(c.evidence)+(c.section?'/'+encodeURIComponent(c.section):'');
  const current=p.id===program&&c.id===id;
  return '<article'+(current?' class="focused"':'')+'><div><div class="proof-standing">'+esc(c.status)+'</div>'+
   '<h3>'+prose(c.question,claimHref(p.id,c.id))+'</h3>'+
   '<small>'+esc(c.id)+(inputs.length?' · Proposed inputs '+inputs.join(', '):' · Starting test')+'</small></div>'+
   '<div><p>'+prose(c.scope)+'</p><p><strong>Remaining test</strong> · '+prose(c.gap)+'</p>'+
   '<p>'+link(c.label,href)+'</p>'+
   (related.length?'<details><summary>Investigations and findings ('+related.length+')</summary>'+
     [...related].reverse().map(t=>'<p>'+esc((t.scope.run||'Planned')+' · '+t.family+' · '+statusOf(t))+
      ' · '+prose(labelOf(t),workHref(t))+(t.gap?'<br>Remaining test · '+prose(t.gap):'')+'</p>').join('')+'</details>':'')+
   '</div></article>';
 }
 const intro='<div class="proof-register"><div class="program-intro"><h1>Proof paths</h1>'+programPicker(selected)+'</div>'+
  '<p>Follow a claim to its proposed inputs, evidence and remaining test. A completed review applies only to the version it examined.</p>'+
  programs.map(p=>'<section class="program-set"><h2>'+esc(p.title)+'</h2><p>'+
   Object.entries(p.notes).map(([name,path])=>link(name,fileUrl(path))).join(' · ')+'</p>'+
   (Object.values(p.claims).map(c=>row(p,c)).join('')||'<p>No proof register published yet.</p>')+'</section>').join('')+
  '<p>'+link('Archived P versus NP proof paths','#proof-history')+'</p></div>';
 if(!selected){
  proofPathsUI();
  area.insertAdjacentHTML('afterbegin',intro);
 }else area.innerHTML=intro;
 wirePicker('proof-paths');
 const focus=area.querySelector('.proof-register article.focused');
 if(focus)focus.scrollIntoView();
}
function reviewDetail(t){
 const review=t.review, pin=review?.pin;
 const warning=t.warning?'<p class="review-warning">'+esc(statusOf(t))+' · Original verdict · '+esc(outcomeNames[t.outcome]||t.outcome)+'</p>':'';
 if(!review)return warning;
 const freeze=review.freeze;
 return '<h2>Independent review</h2>'+warning+
  '<p>First test · '+prose(freeze.test)+' · '+esc(freeze.at)+'</p><p>Prior exposure · '+prose(freeze.exposure)+'</p>'+
  (pin?'<p>Reviewed at '+commitLink(pin.revision)+'</p><ul>'+
    Object.keys(pin.files).map(path=>'<li>'+link(path,gitUrl(pin.revision,path))+'</li>').join('')+'</ul>':'');
}
function graphHeader(view,p){
 const programs=graphPrograms();
 const tabs=[['tree','In focus'],['tree/all','All programs ('+programs.length+')'],
  [p?'connections/'+p.id:'connections','Linked results']];
 const map=library.local?gitUrl(library.revision,'programs/README.md'):sourceUrl('programs/README.md');
 return '<div class="program-intro"><div><h1>Research graph</h1></div>'+
  programPicker(p?.id,programs,'Choose a program')+'</div>'+
  '<div class="program-tools"><div class="program-tabs">'+tabs.map(([key,name])=>
  '<a href="#'+key+'" '+(view===key||view==='connections'&&key.startsWith('connections/')?'aria-current="page"':'')+'>'+name+'</a>').join('')+
  '</div><div class="resource-links">'+(library.programMap?link('How the programs connect',map):'')+
  link('Earlier work','#archive')+'</div></div>';
}
function progressLine(run,includeLink=false){
 const final=run.reports?.find(x=>x.endsWith('-closeout.md'));
 return run.progress&&final?'<p class="progress-note">'+prose(run.progress)+
  (includeLink?' '+link('Final review',fileUrl(final)):'')+'</p>':'';
}
function runCard(run){
 const p=programsById.get(run.program);
 const href='#tree/'+p.id;
 const groups=groupsByRun.get(run);
 const branches=groups.flatMap(g=>g.branches).sort((a,b)=>Number(b.active)-Number(a.active)||
  (b.current.published||'').localeCompare(a.current.published||''));
 const done=run.tickets.filter(t=>t.state==='done').length;
 const checks=run.tickets.filter(t=>t.state==='done'&&t.review?.pin).length;
 const totals=nLabel(done,'return')+' · '+nLabel(checks,'review');
 const work=branches.slice(0,5).map(b=>{
  const t=b.current;
  const style=outcomeStyles[t.warning||t.outcome]||'open';
  return '<li><a class="map-node quick-branch '+style+'" href="'+esc(b.href)+'">'+
   '<span>'+esc(b.title)+'</span><small>'+esc(statusOf(t))+'</small></a></li>';
 });
 return '<section class="map-group focus-card"><div class="section-meta">'+programBadge(p)+
  '<span>'+dateLabel(run.as_of)+'</span></div><a class="map-heading" href="'+href+'">'+
  '<h2>'+esc(p.title)+'</h2><span class="map-arrow" aria-hidden="true">→</span>'+
  '<p class="map-objective">'+esc(run.title)+'</p></a>'+progressLine(run,true)+
  '<div class="card-stats"><strong>Recent investigations</strong><span>'+totals+'</span></div>'+
  '<ul class="map-nodes">'+work.join('')+'</ul><div class="resource-links">'+
  link('All '+branches.length+' investigations →',href)+link('Proof paths','#proof-paths/'+p.id)+
  link('Sprint history',programArchive(p))+'</div></section>';
}
function investigationGrid(groups){
 function branch(b){
  const shown=b.tickets.filter(t=>t.state!=='parked').reverse();
  const recent=[b.current,...shown.filter(t=>t!==b.current)].slice(0,5).map(t=>workNode(t));
  const heading='<h3>'+esc(b.title)+
   (b.run?' <small class="staffed">'+esc(b.role)+(b.active?' · In progress':'')+'</small>':'')+'</h3>';
  return '<section class="map-group">'+nodeCard('map-heading',null,b.href,b.title,heading,
   '<span aria-hidden="true" class="map-arrow">→</span><p class="map-objective">'+prose(b.description)+'</p>')+
   '<ul class="map-nodes">'+recent.map(e=>'<li>'+graphNode(e)+'</li>').join('')+'</ul>'+
   '<a href="'+esc(b.href)+'" class="more-link">All '+nLabel(b.rows.length,'record')+' and sources →</a></section>';
 }
 return '<div class="atlas-grid branch-grid">'+groups.flatMap(g=>g.branches).map(branch).join('')+'</div>';
}
function researchTree(id){
 const programs=graphPrograms();
 const selected=id||selectedProgram();
 const p=programs.find(x=>x.id===selected);
 if(!p&&programsById.has(selected)){archiveHome('program',selected);return}
 const live=programs.filter(x=>x.status==='active');
 const all=selected==='all';
 const focus=all?programs:live.length?live:programs.slice(0,4);
 const intro=all?'Each program shows its latest sprint. Open a program to see every investigation.':
  live.length?nLabel(live.length,'active program')+' · '+link('See paused programs','#tree/all'):
  'No sprints are running. Showing the '+(focus.length===1?'most recently updated program.':focus.length+' most recently updated programs.');
 function programRun(run){
  const s=archiveSprints.get(run.run);
  return '<section class="program-set"><div class="section-meta">'+programBadge(p)+
   '<span>'+s.period+'</span>'+link('Sprint history',programArchive(p))+'</div><h2>'+esc(p.title)+'</h2>'+
   '<h3>'+esc(run.title)+'</h3>'+progressLine(run)+sprintLinks(s)+investigationGrid(groupsByRun.get(run))+'</section>';
 }
 const view=p?'program':all?'tree/all':'tree';
 area.innerHTML='<div class="portfolio">'+graphHeader(view,p)+
  (p?currentRuns(p).map(programRun).join(''):focus.length?
   '<p class="sub">'+intro+'</p><div class="focus-grid">'+focus.flatMap(currentRuns).map(runCard).join('')+'</div>':
   '<p>No active or paused programs. '+link('Browse the archive','#archive')+'</p>')+'</div>';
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
  '<h1>'+esc(b.title)+' · '+esc(b.role)+'</h1><p>'+prose(b.description)+'</p>'+
  fullAssignment(b.current)+
  '<h2>Investigations and findings</h2><ul class="map-nodes">'+[...b.rows].reverse().map(e=>'<li>'+graphNode(e)+'</li>').join('')+'</ul>'+
  (b.sources.length?'<h2>Earlier work</h2>'+b.sources.map(graphNode).join(''):'');
}
function workDetail(key){
 const t=workByKey.get(key);
 if(!t){area.textContent='Unknown result.';return}
 const related=relationPairs(t).map(([rel,x])=>'<p>'+esc(rel)+' · '+prose(labelOf(x),workHref(x))+'</p>');
 const later=workRows.filter(x=>relationPairs(x).some(([,target])=>target===t));
 const paths=Object.entries(t.basis).map(([title,path])=>link(title,fileUrl(path)));
 for(const path of t.evidence||[])paths.push(link(path,fileUrl(path)));
 area.innerHTML='<div class="work-item"><p class="crumb">'+link('Research graph','#tree')+' '+link('Sprint archive',sprintArchive(t.scope))+' '+
  link(t.scope.title+' · '+t.family,'#investigation/'+scopeOf(t.scope)+'/'+t.family)+'</p><span class="badge">'+esc(statusOf(t))+'</span>'+
  '<h1>'+prose(t.description)+'</h1>'+fullAssignment(t)+
  [t.summary,t.test,t.prior,t.significance].filter(Boolean).map(x=>'<p>'+prose(x)+'</p>').join('')+
  (t.obligation?'<p>Proof obligation · '+link(t.obligation,claimHref(t.scope.program,t.obligation))+'</p>':'')+
  (t.premises?'<p>Assumptions · '+prose(t.premises)+'</p>':'')+
  (t.gap?'<p>Remaining test · '+prose(t.gap)+'</p>':'')+reviewDetail(t)+
  (t.published?'<p>Published '+esc(t.published)+'</p>':'')+
  '<h2>Evidence</h2><p>'+[link('Sprint brief',fileUrl(t.scope.brief)),...paths].join(' · ')+'</p>'+
  (related.length?'<h2>Related work</h2>'+related.join(''):'')+
  (later.length?'<h2>Later investigations and reviews</h2>'+later.map(x=>graphNode(workNode(x))).join(''):'')+'</div>';
}

let graphObserver;
function connectionsHome(program,key){
 const programs=graphPrograms();
 const p=programs.find(x=>x.id===(program||selectedProgram()))||programs[0];
 if(!p){researchTree();return}
 const branches=currentRuns(p).flatMap(r=>groupsByRun.get(r).flatMap(g=>g.branches));
 const branch=branches.find(b=>b.key===key)||branches.find(b=>b.active)||branches[0];
 if(!branch){researchTree(p.id);return}
 const hubs=new Set([branch.key]);
 const sources=branch.sources.slice(0,5);
 const rows=branch.tickets.filter(t=>t.state!=='parked').slice(-5).reverse().map(t=>workNode(t));
 const nodes=[sources,[branch],rows];
 const edges=[...sources.map(s=>[s.id,branch.key]),...rows.map(r=>[branch.key,r.id])];
 const labels=['Earlier work','Investigation','Recent findings'];
 area.innerHTML='<div class="portfolio">'+graphHeader('connections',p)+
  '<div class="connection-heading"><h2>'+link(p.title,'#tree/'+p.id)+'</h2>'+
  '<label class="program-pick">Investigation<select id="branch-picker">'+branches.map(b=>
   '<option value="'+esc(b.key)+'"'+(b===branch?' selected':'')+'>'+esc(b.title)+'</option>').join('')+'</select></label></div>'+
  '<p class="sub">Lines trace cited work and assignments. They include unverified leads. '+link('All findings and sources →',branch.href)+'</p>'+
  '<div class="graph-window"><div id="links-graph"><svg aria-hidden="true"></svg>'+
  nodes.map((col,i)=>'<section><h2>'+labels[i]+'</h2><div>'+(col.map(e=>i===1?
   '<a class="graph-hub" data-node="'+esc(e.key)+'" href="'+esc(e.href)+'">'+esc(e.title)+'</a>':graphNode(e)).join('')||
    '<p class="sub">No entries yet.</p>')+'</div></section>').join('')+'</div></div></div>';
 wirePicker('connections');
 $('branch-picker').onchange=e=>{location.hash='connections/'+p.id+'/'+e.target.value};
 /* SVG renderer */
}
function researchHighlights(id){
 const all=library.highlights;
 const featured=all.filter(h=>h.featured), other=all.filter(h=>!h.featured);
 const href=h=>'#highlights/'+h.id;
 function status(h){
  if(!h.paper)return '<span class="hl-status">Evidence only</span>';
  const caption=h.draft==='attribution'?'Attribution pending':h.draft?'Provisional draft':'Preprint available';
  return '<a class="hl-paper'+(h.draft?' hl-draft':'')+'" href="'+esc(library.local?sourceUrl(h.paper):h.paper)+
   '" target="_blank" rel="noopener" aria-label="'+esc(caption+' · PDF of '+h.title)+'">'+caption+' ↗</a>';
 }
 const title=h=>'<h3>'+link(h.title,href(h))+'</h3>';
 const field=h=>'<span class="hl-field">'+esc(h.field)+'</span>';
 const summary=h=>'<p>'+prose(h.result)+'</p>';
 const intro='<p class="crumb">'+link('All research highlights','#highlights')+'</p>';
 function feature(h){
  return '<article class="hl-feature">'+field(h)+title(h)+summary(h)+
   '<div class="hl-actions">'+link('Evidence and scope →',href(h))+status(h)+'</div></article>';
 }
 function row(h){
  return '<article class="hl-row"><div>'+field(h)+title(h)+'</div>'+summary(h)+
   '<div class="hl-actions">'+link('Evidence and scope →',href(h))+status(h)+'</div></article>';
 }
 if(!id){
  const countPapers=items=>new Set(items.filter(h=>h.paper).map(h=>h.paper)).size;
  const available=countPapers(all.filter(h=>!h.draft));
  const drafts=countPapers(all.filter(h=>h.draft));
  area.innerHTML='<div class="highlights"><header><h1>Research highlights</h1>'+
   '<p>Featured results address a published question or establish a broad theorem. Each highlight links to an independent internal check and its limits. “Preprint available” means the manuscript also has an attribution review. Priority remains open.</p>'+
   '<div class="hl-counts">'+all.length+' findings <span>·</span> '+featured.length+' featured <span>·</span> '+
   available+' preprints available'+(drafts?' <span>·</span> '+drafts+(drafts===1?' draft':' drafts')+' under review':'')+'</div></header>'+
   '<h2>Featured results</h2><div class="hl-grid">'+featured.map(feature).join('')+'</div>'+
   '<h2>Further research highlights</h2>'+other.map(row).join('')+'</div>';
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
