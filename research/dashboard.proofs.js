// Read the author's actual register. A confirmed result does not change a
// claim's status, and a proposed input is not a verified proof step.
const claimHref=(program,id)=>'#proof-paths/'+program+'/'+id;
const proofPrograms=()=>[...library.programs].filter(p=>Object.keys(p.claims).length)
 .sort((a,b)=>recentFirst(sprintsOf(a)[0]||{},sprintsOf(b)[0]||{}));
const claimWork=(p,c)=>workRows.filter(t=>t.scope.program===p.id&&t.obligation===c.id);
function entryClaim(p){
 const run=currentRuns(p)[0];
 const recent=run?.tickets.filter(t=>t.state==='active'||t.state==='done')||[];
 const counts=new Map();
 for(const t of recent)counts.set(t.obligation,(counts.get(t.obligation)||0)+1);
 return Object.values(p.claims).sort((a,b)=>(counts.get(b.id)||0)-(counts.get(a.id)||0))[0];
}
function proofDirectory(){
 const programs=proofPrograms();
 const claims=programs.flatMap(p=>Object.values(p.claims).map(c=>({p,c})));
 const example=programs.map(p=>({p,c:entryClaim(p)}));
 area.innerHTML='<div class="proof-register"><div class="program-intro"><div><h1>Proof paths</h1>'+
  '<p>Choose a question to see what it assumes, what depends on it and what remains open.</p></div>'+
  programPicker('',programs)+'</div>'+
  '<div class="proof-search"><input id="claim-search" type="search" aria-label="Search proof questions" placeholder="Search '+
  claims.length+' questions, assumptions and remaining tests">'+
  link('Archived P versus NP proof paths →','#proof-history')+'</div>'+
  '<p id="question-count" class="sub" role="status"></p><div class="proof-directory" id="question-list"></div>'+
  '<button type="button" id="question-more">Show more</button></div>';
 wirePicker('proof-paths');
 const input=$('claim-search'),list=$('question-list'),more=$('question-more');
 input.value=new URLSearchParams(location.hash.split('?')[1]).get('q')||'';
 let limit=12;
 function draw(){
  const q=input.value.trim().toLowerCase();
  const rows=q?claims.filter(({p,c})=>[p.title,c.id,c.question,c.scope,c.status,c.gap].join(' ').toLowerCase().includes(q)):example;
  $('question-count').textContent=q?nLabel(rows.length,'matching question'):
   'One starting question per program, chosen by the number of investigations in its latest sprint.';
  list.innerHTML=rows.slice(0,limit).map(({p,c})=>
   '<a href="'+claimHref(p.id,c.id)+'" class="question-row">'+
   '<strong>'+esc(p.title)+'</strong><span>'+esc(c.question)+'</span><small>'+
   (q?esc(c.status):nLabel(Object.keys(p.claims).length,'question'))+' →</small></a>').join('');
  more.hidden=rows.length<=limit;
  typesetProse(list);
 }
 input.oninput=()=>{
  history.replaceState(null,'','#proof-paths'+(input.value?'?'+new URLSearchParams({q:input.value}):''));
  limit=12;draw();
 };
 more.onclick=()=>{limit+=12;draw()};
 draw();
}
function proofRail(items,selected){
 return '<details class="claim-rail"'+(matchMedia('(max-width: 850px)').matches?'':' open')+'>'+
  '<summary>All questions ('+items.length+')</summary><ol>'+items.map(([key,title,href],i)=>
   '<li><a href="'+esc(href)+'"'+(key===selected?' aria-current="page"':'')+'><span>'+
   String(i+1).padStart(2,'0')+'</span><span>'+esc(title)+'</span></a></li>').join('')+'</ol></details>';
}
function programPaths(program,id){
 const p=programsById.get(program||selectedProgram());
 if(!p||!Object.keys(p.claims).length){proofDirectory();return}
 const c=id&&Object.hasOwn(p.claims,id)?p.claims[id]:entryClaim(p);
 const questions=Object.values(p.claims);
 const inputs=c.inputs.map(key=>p.claims[key]);
 const next=questions.filter(x=>x.inputs.includes(c.id));
 const proof=fileUrl(c.evidence)+(c.section?'/'+encodeURIComponent(c.section):'');
 const work=claimWork(p,c);
 function neighbors(title,rows){
  return rows.length?'<section><h3>'+title+'</h3>'+rows.map(r=>'<a class="claim-neighbor" href="'+
   claimHref(p.id,r.id)+'">'+esc(r.question)+' <span aria-hidden="true">→</span></a>').join('')+'</section>':'';
 }
 const links=neighbors('Proposed inputs',inputs)+neighbors('Claims using this input',next);
 const views=questions.map(q=>[q.id,q.question,claimHref(p.id,q.id)]);
 area.innerHTML='<div class="proof-register">'+
  '<div class="program-intro"><div><p class="crumb">'+link('Proof paths','#proof-paths')+' '+
  link('Sprint history',programArchive(p))+'</p><h1>'+esc(p.title)+'</h1></div>'+programPicker(p.id,proofPrograms())+'</div>'+
  '<div class="claim-layout">'+proofRail(views,c.id)+'<div class="claim-reader">'+
  '<section class="claim-focus"><div class="section-meta">Register · '+esc(c.id)+'<span class="claim-status">'+esc(c.status)+'</span></div>'+
  '<h2>'+prose(c.question)+'</h2><h3>Scope</h3><p>'+prose(c.scope)+'</p>'+
  '<h3>Remaining test</h3><p>'+prose(c.gap)+'</p>'+
  '<div class="resource-links">'+link(c.label==='Source'?'Read the evidence':c.label,proof)+
  (p.notes['Proof register']?link('Full register',fileUrl(p.notes['Proof register'])):'')+
  link('Research graph','#tree/'+p.id)+'</div></section>'+
  (links?'<div class="claim-edges">'+links+'</div>':'<p class="sub">No links to other claims in this register.</p>')+
  '<h2>Investigations and findings</h2><p class="sub">Reviews cover the cited revision and scope. The register records the broader claim separately.</p>'+
  '<div id="claim-work"></div></div></div></div>';
 wirePicker('proof-paths');
 workList($('claim-work'),work);
}
function workList(element,tickets){
 if(!tickets.length){element.innerHTML='<p>No linked investigations.</p>';return}
 const groups={
  Findings:t=>t.state!=='parked'&&!t.review,
  Reviews:t=>t.state!=='parked'&&t.review,
  Parked:t=>t.state==='parked',
 };
 const filters=Object.entries(groups).map(([name,test])=>[name,tickets.filter(test)]).filter(([,rows])=>rows.length);
 const ongoing=tickets.filter(t=>t.state!=='parked');
 if(filters.length>1&&filters.some(([name])=>name==='Reviews')&&filters.some(([name])=>name==='Findings')){
  filters.unshift(['All work',ongoing]);
 }
 element.innerHTML='<div class="record-filters" role="group" aria-label="Filter work">'+filters.map(([name,rows],i)=>
  '<button type="button" data-filter="'+i+'">'+name+' ('+rows.length+')</button>').join('')+
  '</div><ul class="record-list"></ul><button class="show-more" type="button">Show more</button>';
 const list=element.querySelector('ul'),more=element.querySelector('.show-more');
 const buttons=[...element.querySelectorAll('[data-filter]')];
 let offset,rows;
 function append(){
  const batch=rows.slice(offset,offset+5);
  const fragment=document.createDocumentFragment();
  for(const t of batch){
   const node=workNode(t);
   node.label=[dateLabel(t.published),node.label].filter(Boolean).join(' · ');
   const li=document.createElement('li');
   li.innerHTML=graphNode(node);
   fragment.append(li);
  }
  typesetProse(fragment);list.append(fragment);
  offset+=batch.length;more.hidden=offset>=rows.length;
 }
 function select(i){
  rows=filters[i][1].slice().reverse().sort((a,b)=>Number(b.state==='active')-Number(a.state==='active')||
   (b.published||'').localeCompare(a.published||''));
  buttons.forEach((el,j)=>el.setAttribute('aria-pressed',String(i===j)));
  offset=0;list.replaceChildren();append();
 }
 buttons.forEach((el,i)=>{el.onclick=()=>select(i)});
 more.onclick=append;select(0);
}

// Keep the archived tests, conclusions and citations together in their original
// order, with one selected route instead of a second atlas on the same screen.
function historicalProofs(id,groups,summaries,node,cutoff){
 const [key,title,items]=groups.find(([key])=>key===id)||groups[0];
 const route=summaries.find(([k])=>key===k);
 const rail=groups.map(([k,t])=>[k,t,'#proof-history/'+k]);
 const detail=route?['Reported result','Test at the time','Proposed implication'].map((label,i)=>
  '<h3>'+label+'</h3><p>'+prose(route[i+2])+'</p>').join(''):'';
 area.innerHTML='<div class="proof-register"><p class="crumb">'+link('Proof paths','#proof-paths')+
  ' '+link('P versus NP archive','#archive/program/p-vs-np')+'</p><h1>Archived P versus NP proof paths</h1>'+
  '<p class="sub">Historical questions · 14 December 2026 · '+commitLink(cutoff)+'</p>'+
  '<div class="claim-layout">'+proofRail(rail,key)+'<div class="claim-reader">'+
  '<section class="claim-focus"><h2>'+esc(title)+'</h2>'+detail+
  (key==='physical'?link('Guarded-image obstruction',gitUrl(cutoff,'branches/why-the-eighth-prism-layer-cannot-be-the-guarded-sat-print.md')):'')+'</section>'+
  '<h2>'+nLabel(items.length,'step')+'</h2><ol class="route-list"></ol>'+
  '<button type="button" class="show-more">Show more steps</button></div></div>'+
  '<details class="assignment"><summary>Proof endpoints</summary><p>SAT in P gives P = NP. SAT in RP implies SAT in BQP. SAT in BQP gives P = NP under the external premise P = BQP. Excluding SAT from P would establish P ≠ NP. These endpoints remain open.</p></details></div>';
 const list=area.querySelector('.route-list'),more=area.querySelector('.show-more');
 let offset=0;
 function append(){
  const next=items.slice(offset,offset+5);
  list.insertAdjacentHTML('beforeend',next.map(row=>node(row,true)).join(''));
  offset+=next.length;more.hidden=offset>=items.length;
  typesetProse(list);
 }
 more.onclick=append;append();
}
