// Wrapped navigation changes height with the viewport and browser zoom.
const atlasNav=document.querySelector('body>nav[aria-label="Atlas navigation"]');
function measureNavigation(){
 document.documentElement.style.setProperty('--atlas-nav-height',atlasNav.offsetHeight+'px');
}
measureNavigation();
new ResizeObserver(measureNavigation).observe(atlasNav);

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
 return nodeCard('map-node '+e.status,e.id,e.href,e.title,'<small>'+esc(e.label)+'</small>',prose(e.title));
}
function runGroups(run){
 const groups=new Map();
 for(const role of run.roles){
  const tickets=run.tickets.filter(t=>t.family===role);
  if(!tickets.length)continue;
  const title=Object.keys(run.groups).find(k=>run.groups[k].includes(role))||'Investigations';
  const key=scopeOf(run)+'/'+role;
  const current=tickets.find(t=>t.state==='active')||tickets.at(-1);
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
function graphSets(){
 const selected=selectedProgram();
 const result=[];
 for(const p of library.programs){
  if(selected&&p.id!==selected)continue;
  const runs=library.runs.filter(r=>r.program===p.id);
  for(const r of runs){
   const reports=r.reports.map(path=>link(path.split('/').pop(),fileUrl(path)));
   const timing=r.run?r.run+' · '+r.status+' · '+r.as_of:r.hours[1]+' hours · '+r.hours[0]+' hours for new tickets';
   result.push({program:p,title:r.title,kind:r.run?'Sprint run':'Planned sprint',run:r,groups:groupsByRun.get(r),
     notes:[esc(timing),link('Sprint brief',fileUrl(r.brief)),...reports].join(' · ')});
  }
  if(p.historical_graph){
   result.push({program:p,title:'The computational value of information',kind:'Earlier research',
    notes:link('Evidence log',fileUrl('metrics/information-dec20b/README.md'))+' · '+link('Evidence through '+latestRev(),gitUrl(treeModel.through)),
    groups:portfolio().map(g=>({title:g.title,branches:g.branches.map(b=>({...b,
     href:directionHref(b.key),title:programObjectives[b.key]?.[0]||b.root.title,
     description:programObjectives[b.key]?.[1]||b.root.reason}))}))});
  }
 }
 return result;
}
function programPicker(selected){
 return '<label class="program-pick">Program<select id="research-program"><option value="">All programs</option>'+
  library.programs.map(p=>'<option value="'+esc(p.id)+'"'+(p.id===selected?' selected':'')+'>'+esc(p.title)+'</option>').join('')+
  '</select></label>';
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
 wirePicker();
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
function graphHeader(view){
 const selected=selectedProgram(),p=programsById.get(selected);
 const title=p?p.title:'Research graph';
 const tabs=[['tree','Investigations'],['connections','Linked results']];
 return '<div class="program-intro"><div><h1>'+esc(title)+'</h1></div>'+
  programPicker(selected)+'</div><div class="program-tools"><div class="program-tabs">'+tabs.map(([key,name])=>
  '<a href="#'+key+'" '+(view===key?'aria-current="page"':'')+'>'+name+'</a>').join('')+'</div>'+
  '<span class="program-status">'+(library.programMap?link('How the programs connect',library.local?gitUrl(library.revision,'programs/README.md'):sourceUrl('programs/README.md'))+' · ':'')+
  library.runs.filter(r=>!selected||r.program===selected).flatMap(r=>r.tickets).filter(t=>t.state==='active').length+' active investigations</span></div>';
}
function wirePicker(){
 $('research-program').onchange=event=>{
  const url=new URL(location.href);
  if(event.target.value)url.searchParams.set('program',event.target.value);
  else url.searchParams.delete('program');
  if(url.hash.startsWith('#proof-paths/'))url.hash='proof-paths';
  history.replaceState(null,'',url);
  route();
 };
}
function researchTree(){
 function branch(b){
  const recent=b.rows.filter(e=>e.title!==b.description||!b.sources.length).slice(-3);
  const heading='<h3>'+esc(b.title)+
   (b.run?' <small class="staffed">'+esc(b.role)+(b.active?' · In progress':'')+'</small>':'')+'</h3>';
  return '<section class="map-group">'+nodeCard('map-heading',null,b.href,b.title,heading,
   '<span aria-hidden="true" class="map-arrow">→</span><p class="map-objective">'+prose(b.description)+'</p>')+
   '<ul class="map-nodes">'+
   [...b.sources,...recent].map(e=>'<li>'+graphNode(e)+'</li>').join('')+'</ul></section>';
 }
 area.innerHTML='<div class="portfolio">'+graphHeader('tree')+graphSets().map(s=>
  '<section class="program-set"><div class="program-context">Program · '+link(s.program.title,fileUrl('programs/'+s.program.id+'/README.md'))+
  '<span aria-hidden="true"> / </span><strong>'+esc(s.kind)+'</strong></div>'+
  '<h2>'+esc(s.title)+'</h2><p class="sub">'+s.notes+'</p><div class="program-columns">'+s.groups.map(({title,branches},i)=>
  '<section><h2><span>'+String(i+1).padStart(2,'0')+'</span>'+esc(title)+'</h2>'+
  branches.map(branch).join('')+'</section>').join('')+'</div></section>').join('')+'</div>';
 wirePicker();
}
function fullAssignment(t){
 if(t.question===t.description)return '';
 return '<details class="assignment"><summary>Full assignment</summary><p>'+prose(t.displayQuestion||t.question)+'</p></details>';
}
function investigation(key){
 const b=branchById.get(key);
 if(!b){area.textContent='Unknown investigation.';return}
 area.innerHTML='<p class="crumb">'+link('Research graph','#tree')+' '+link('Sprint brief',fileUrl(b.run.brief))+'</p>'+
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
 area.innerHTML='<div class="work-item"><p class="crumb">'+link('Research graph','#tree')+' '+link('Research archive','#archive')+' '+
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

// This index deliberately takes no program argument. Retain null outcomes,
// corrections and unverified returns with their own labels and source links.
function archiveIndex(decisionRows){
 const rows=[];
 const normal=x=>String(x).toLowerCase().replace(/[-‐‑–_]/g,' ');
 function add(title,href,label,status,fields){
  const nullResult=status==='failure'||label.startsWith('Inconclusive')?'null results':'';
  rows.push({title,href,label,status,text:normal([title,label,status,nullResult,...fields].join(' '))});
 }
 const returned=workRows.filter(t=>t.state==='done'||t.outcome||t.state==='parked');
 for(const t of returned.sort((a,b)=>(b.published||'').localeCompare(a.published||''))){
  add(labelOf(t),workHref(t),statusOf(t)+' · '+t.scope.run+' · '+t.family,outcomeStyles[t.warning||t.outcome]||'park',
   [t.key,t.description,t.question,t.summary,t.test,t.outcome,t.obligation,t.premises,t.gap,t.review?.pin?.revision,t.prior,t.significance,t.subjects,t.evidence,t.edges,t.scope.program,t.scope.title]);
 }
 add('What does it cost to learn the question later?','#sensor','Interactive sensor example','record',
  ['four reports','one sixth','finite decision comparison']);
 for(const e of [...decisionRows].reverse()){
  add(e.title,'#decision/'+e.id,recordLabel(e),e.status,[e.id,e.reason,e.evidence,e.relates]);
 }
 for(const e of meta.entries){
  add(e.short||e.title,'#case/'+e.id,names[e.status],e.status,[e.id,e.title,e.caption,e.note,e.origin,e.src,e.proofs]);
 }
 for(const [name,path,members] of library.catalogue){
  const [page,fragment]=path.split('#');
  add(name,fileUrl(page)+'#'+fragment,'Result catalogue · '+fragment.slice(7),'record',members);
 }
 for(const r of library.runs)for(const path of r.reports){
  add(path.split('/').pop(),fileUrl(path),'Sprint report · '+r.run,'record',[path,r.title]);
 }
 for(const [path,title] of library.reports){
  if(!archiveNav.reports[path])add(title,fileUrl(path),'Research note','record',[path]);
 }
 for(const [path,report] of Object.entries(archiveNav.reports)){
  add(report.title,reportUrl(path),'Research report','record',[report.topic,path,report.date]);
 }
 const input=$('treeq'),hits=$('treehits');
 input.placeholder='Search all results, null results and evidence';
 hits.innerHTML='<p class="sub">All programs · '+decisionRows.length+' decisions · '+meta.entries.length+
  ' historical cases · '+library.catalogue.length+' catalogue families · '+returned.length+' ticket returns and parked investigations</p>'+
  '<details id="archive-index"><summary>Browse all records</summary><ul id="archive-rows" class="map-nodes"></ul><button id="archive-more">Show more</button></details>';
 const box=$('archive-index'),list=$('archive-rows'),more=$('archive-more');
 let matches=rows,offset=0;
 function append(){
  const next=matches.slice(offset,offset+60);
  for(const e of next){
   const li=document.createElement('li');
   li.innerHTML=graphNode(e);
   list.append(li);
  }
  offset+=next.length;more.hidden=offset>=matches.length;
  typesetProse(list);
 }
 function refresh(){
  const q=normal(input.value.trim());
  matches=q?rows.filter(e=>e.text.includes(q)):rows;
  offset=0;list.replaceChildren();
  box.querySelector('summary').textContent=q?matches.length+' matching records':'Browse all '+rows.length+' records';
  box.open=Boolean(q);
  if(box.open)append();
 }
 more.onclick=append;
 box.ontoggle=()=>{if(box.open&&!offset)append()};
 input.oninput=refresh;refresh();
}
let graphObserver;
function connectionsHome(){
 const sets=graphSets();
 const branches=sets.flatMap(s=>s.groups.flatMap(g=>g.branches.map(b=>({...b,program:s.program,kind:s.kind}))));
 const hubs=new Set(branches.map(b=>b.key));
 const sources=[...new Map(branches.flatMap(b=>b.sources.map(x=>[x.id,x]))).values()];
 const nodes=[sources,branches,branches.flatMap(b=>b.rows.slice(-3))];
 const edges=branches.flatMap(b=>[...b.sources.map(s=>[s.id,b.key]),...b.rows.slice(-3).map(r=>[b.key,r.id])]);
 const labels=['Earlier results and arguments','Research directions','Questions and latest findings'];
 area.innerHTML='<div class="portfolio">'+graphHeader('connections')+
 '<p class="sub">Follow an earlier result through an investigation to its latest findings. Lines include unverified leads.</p>'+
 '<div class="graph-window" tabindex="0" aria-label="Linked results, scroll horizontally on small screens"><div id="links-graph"><svg aria-hidden="true"></svg>'+
 nodes.map((col,i)=>'<section><h2>'+labels[i]+'</h2><div>'+col.map(e=>i===1?
 '<a class="graph-hub" data-node="'+esc(e.key)+'" href="'+esc(e.href)+'">'+
 '<small>'+esc(e.program.title)+' · '+esc(e.run?.run||e.kind)+'</small><br>'+esc(e.title)+'</a>':graphNode(e)).join('')+'</div></section>').join('')+
 '</div></div></div>';
 wirePicker();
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
