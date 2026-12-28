'use strict';
const D=window.DESIGN, C=D.classes, S=D.skills, P=D.policy;
const root=document.querySelector('main'), tree=document.querySelector('#tree'), search=document.querySelector('#search');
const REPO='https://github.com/rudamaia/interlude-of-the-storm';
const races={HUMAN:'Human',ELF:'Elf',DARK_ELF:'Dark Elf',ORC:'Orc',DWARF:'Dwarf'};
const e=v=>String(v??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
const cls=k=>C[String(k)];
const name=k=>S[String(k)]?.name??'Skill #'+k;
const icon=(id,kind='skills')=>D.icons?.[kind]?.includes(String(id))?'<img class="game-icon" src="icons/'+kind+'/'+encodeURIComponent(id)+'.png" alt="" loading="lazy" width="48" height="48">':'';
const skillLink=(id,extra='')=>'<a '+(extra?'class="'+extra+'" ':'')+'href="#skill/'+encodeURIComponent(id)+'">'+e(name(id))+'</a>';
const classLink=(c,tab=activeTab())=>'<a href="'+classHref(c,tab)+'">'+e(c.name)+'</a>';
const status=c=>'<span class="tag '+(c.reviewed?'ok':'warn')+'">'+(c.reviewed?'Reviewed design':'Source only · unreviewed')+'</span>';
const sorted=Object.values(C).sort((a,b)=>a.name.localeCompare(b.name));
const resolvedNaturalClasses=id=>sorted.filter(c=>c.reviewed&&c.natural.includes(String(id)));
// Historical audit membership cannot override a later resolved class design.
const laterNaturalDesign=id=>Boolean(P.fallbacks[String(id)]?.notPlayablyGrantedFromThisPolicy&&resolvedNaturalClasses(id).length);
const children=id=>sorted.filter(c=>c.parent===id);
const current=()=>decodeURIComponent(location.hash.slice(1)||'classes').split('/');
const progressionTabs={skills:'Skills & talents',equipment:'Equipment',tattoos:'Tattoos'};
const activeTab=()=>{const [section,id,tab]=current();const key=section==='class'?tab:section==='classes'?id:null;return Object.hasOwn(progressionTabs,key)?key:'skills'};
const classHref=(c,tab=activeTab())=>'#class/'+c.id+(tab==='skills'?'':'/'+tab);
function tabNav(tab,base){
 return '<nav class="progression-tabs" aria-label="Progression view">'+Object.entries(progressionTabs).map(([id,label])=>'<a href="'+base+(id==='skills'?'':'/'+id)+'" '+(id===tab?'aria-current="page"':'')+'>'+label+'</a>').join('')+'</nav>';
}
let showSourceRanks=false;
const familyOpen=new Map();
const branchSelections=new Map();
let filter='all';
const issue=(subject,body)=>REPO+'/issues/new?title='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body+'\n\nReference decision: #'+D.decision);
function suggestion(subject,body){return '<a class="button" href="'+e(issue(subject,body))+'">Suggest change ↗</a>'}
function showTree(){
 const q=search.value.trim().toLowerCase(), [section,sel]=current();
 let h='';
 function render(c,depth){
  if((filter==='all'||c.reviewed)&&(!q||c.name.toLowerCase().includes(q)))h+='<a class="tree-link '+(c.reviewed?'review':'')+'" style="padding-left:'+Math.min(8+depth*13,58)+'px" '+(section==='class'&&String(c.id)===sel?'aria-current="page"':'')+' href="'+classHref(c)+'"><span class="dot"></span>'+e(c.name)+'</a>';
  for(const k of children(c.id))render(k,depth+1);
 }
 for(const [id,label] of Object.entries(races)){
  const before=h.length;h+='<div class="race">'+label+'</div>';const after=h.length;
  for(const c of sorted.filter(c=>c.race===id&&c.parent===null))render(c,0);
  if(after===h.length)h=h.slice(0,before);
 }
 if(q){const ss=Object.entries(S).filter(([id,s])=>(s.name+' '+id).toLowerCase().includes(q)).slice(0,20);if(ss.length)h+='<div class="race">Skills</div>'+ss.map(([id,s])=>'<a class="tree-link" href="#skill/'+encodeURIComponent(id)+'">'+e(s.name)+'</a>').join('')}
 tree.innerHTML=h||'<p>No results.</p>';
}
function hero(title,desc,extra='',eyebrow='Design Atlas'){
 return '<section class="hero"><div class="eyebrow">'+e(eyebrow)+'</div><div class="header-line"><h1>'+e(title)+'</h1>'+extra+'</div><p class="lead">'+e(desc)+'</p></section>';
}
const gradeFor={1:'NG',10:'D',20:'C',30:'B',35:'A',40:'S'};
const sourceRankLevel=(c,id)=>{
 const rows=c.ancestry.flatMap(k=>cls(k).sourceRows).filter(r=>String(r[0])===String(id));
 return rows.length?Math.min(...rows.map(r=>r[2])):null;
};
function slotIdentity(s){return JSON.stringify([s.key,s.id??s.label,s.weapons??[],s.minCharges,s.maxCharges,s.talent])}
const numberFormat=n=>Number(n).toLocaleString('en-US',{maximumFractionDigits:3});
function approvedEffect(id,rank){
 const v=D.passiveConversions.approvedMagnitudes[String(id)];
 const f=P.fallbacks[String(id)];
 const range=values=>rank&&values[rank-1]!=null?numberFormat(values[rank-1]):values.map(numberFormat).join(' / ');
 if(v){
  if(v.accuracy!=null)return '+'+v.accuracy+' Accuracy · 0 MP';
  if(v.criticalDamageFlat)return '+'+range(v.criticalDamageFlat)+' basic-attack critical damage · 0 MP';
  if(v.darkResistancePercent)return '+'+range(v.darkResistancePercent)+'% Dark resistance · 0 MP';
  if(v.flatPDefRanks)return '+'+range(v.flatPDefRanks)+' P.Def · ×'+numberFormat(v.shieldBlockChanceMultiplier)+' block chance';
  if(v.additionalShieldDefenseEndpoints)return '+'+v.additionalShieldDefenseEndpoints.map(numberFormat).join('–')+' additional shield defense · upgrades Guard Stance';
 }
 if(f&&(f.designScope==='approved_reviewed'||laterNaturalDesign(id))){
  const m=f.magnitude;
  if(m.ranks)return range(m.ranks)+' '+m.unit+' · 0 MP';
  return magnitude(f)+' · 0 MP';
 }
 return null;
}
function sourceMetrics(id,rank,kind){
 const rows=D.sourceStats?.[String(id)]??{};
 const selected=rank?rows[String(rank)]:null;
 const all=rank?(selected?[selected]:[]):Object.values(rows);
 const value=(field,scale=1)=>{
  const values=all.map(r=>r[field]).filter(v=>v!=null&&v>=0).map(v=>v/scale);
  if(!values.length)return null;
  const min=Math.min(...values),max=Math.max(...values);
  return min===max?numberFormat(min):numberFormat(min)+'–'+numberFormat(max);
 };
 if(kind==='active'){
  const parts=[value('power')!==null?'Power '+value('power'):null,value('mp')!==null?'MP '+value('mp'):null,all.some(r=>r.mpInitial>0)?'Initial MP '+value('mpInitial'):null,all.some(r=>r.hp>0)?'HP '+value('hp'):null,value('reuseMs',1000)!==null?'CD '+value('reuseMs',1000)+'s':null];
  return parts.filter(Boolean).join(' · ');
 }
 const ops=(selected?.effects??all[0]?.effects??[]).slice(0,2).map(o=>{
  const symbol=o.operation==='mul'?'×':o.operation==='sub'?'−':o.operation==='add'?'+':'';
  return symbol+numberFormat(o.value)+' '+o.stat+(o.condition_xml?' (cond.)':'');
 });
 return ops.join(' · ')+(ops.length&&!rank?' (first documented rank)':'');
}
function cardMetrics(id,kind,rank){
 if(!id)return '';
 const approved=approvedEffect(id,rank);
 if(approved)return '<small class="metric approved"><b>Approved design</b> '+e(approved)+'</small>';
 const ref=sourceMetrics(id,rank,kind);
 return ref?'<small class="metric reference"><b>Source</b> '+e(ref)+'</small>':'';
}
function timelineCard(kind,title,meta,id,level,rank,iconId=id){
 const compact=kind==='passive';
 const label=id?'<a href="#skill/'+encodeURIComponent(id)+'">'+e(title)+'</a>':e(title);
 const metric=id?cardMetrics(id,kind,rank):'';
 return '<article class="timeline-card '+kind+'" aria-label="'+e(title+(level?' · Lv '+level:'')+(meta?' · '+meta:''))+'">'+
 icon(iconId)+'<div class="timeline-copy">'+(!compact?'<div class="event-meta"><span class="event-type">'+({active:'Active',talent:'Talent',gate:'Milestone'}[kind])+'</span></div>':'')+
 '<strong>'+label+'</strong>'+(!compact&&meta?'<small>'+e(meta)+'</small>':'')+
 (compact?'<div class="passive-metric">'+metric+'</div>':metric)+'</div></article>';
}
const endLevel=c=>c.level===1?9:c.level===10?19:c.level===20?29:40;
const effectiveLevel=level=>level<=10?1+(level-1)*19/9:level<=20?20+(level-10)*2:level<=30?40+(level-20)*2.8:68+(level-30)*1.2;
const mappedLevel=source=>Array.from({length:40},(_,i)=>i+1).find(l=>effectiveLevel(l)+1e-7>=source)??null;
function gearCards(c,grade){
 const families=new Set([...c.weapons,...c.armor,...(String(c.shield).toLowerCase()==='no'||String(c.shield).toLowerCase()==='none' ? []:['Shield'])]);
 return D.gear.filter(g=>g.grade===grade&&families.has(g.family)).map(g=>'<div class="gear-entry" title="'+e(g.family+' · '+g.name)+'">'+icon(g.id,'gear')+'<span>'+e(g.name)+'</span></div>').join('');
}
function equipmentAt(c,grade){
 return '<section class="timeline-equipment"><h4>Equipment '+grade+'</h4><div class="gear-list">'+gearCards(c,grade)+'</div></section>';
}
function tattooOptions(c,lv){
 const config=D.tattoos.milestones.find(m=>m.level===lv);
 if(!config)return [];
 const permitted=c.level===1?children(c.id).map(x=>x.id):[c.id];
 // At the first job use ordinary permissions with approved Greater Dye remapping.
 const eligibilityGrade=c.level<=10?'Dye':'Greater Dye';
 const eligible=new Set(D.tattoos.items.filter(i=>i.grade===eligibilityGrade&&i.potency===1&&permitted.every(id=>i.classes.includes(id))).map(i=>i.gain+'/'+i.loss));
 return D.tattoos.items.filter(i=>i.grade===config.grade&&i.potency<=config.maxPotency&&eligible.has(i.gain+'/'+i.loss));
}
function tattooCards(c,lv){
 const config=D.tattoos.milestones.find(m=>m.level===lv);
 if(!config)return '';
 const options=tattooOptions(c,lv);
 const pairs=new Map();
 for(const i of options){const key=i.gain+'/'+i.loss; if(!pairs.has(key))pairs.set(key,[]);pairs.get(key).push(i)}
 return '<section class="tattoo-milestone"><h4> Tattoos · '+config.slots+' '+(config.slots===1?'slot':'slots')+' · up to +'+config.maxPotency+'/−'+config.maxPotency+'</h4><div class="dye-grid">'+[...pairs.values()].map(items=>{
  const i=items.at(-1);
  return '<div class="dye-entry" title="'+e(items.map(x=>x.name).join(' | '))+'">'+icon(i.icon,'dyes')+'<div><span class="dye-gain">+'+i.gain+'</span> <span class="dye-loss">−'+i.loss+'</span><small>'+e(i.grade)+' · '+items.map(x=>x.potency).join('/')+'</small></div></div>'
 }).join('')+'</div></section>';
}
function rankEvents(c){
 const allowed=new Map(c.slots.filter(s=>s.id&&!s.talent).map(s=>[String(s.id),'active']));
 for(const id of c.natural)allowed.set(String(id),'passive');
 const rows=c.ancestry.flatMap(k=>cls(k).sourceRows);
 const byLevel=new Map();
 for(const [id,rank,source] of rows){
  const kind=allowed.get(String(id)),lv=mappedLevel(source);
  if(!kind||lv==null||lv<=c.level||lv>endLevel(c))continue;
  const key=lv+'|'+id;
  const prev=byLevel.get(key);
  if(!prev||rank>prev.rank)byLevel.set(key,{id,rank,source,lv,kind});
 }
 return [...byLevel.values()].sort((a,b)=>a.lv-b.lv||name(a.id).localeCompare(name(b.id)));
}
function slotLabel(s){return s.key+' · '+(s.label??name(s.id))+(s.weapons?.length?' ('+s.weapons.join('/')+')':'')}
function stageChanges(c){
 const parent=c.parent==null?null:cls(c.parent);
 const prev=parent?.slots??[], next=c.slots;
 const oldKeys=new Set(prev.map(slotIdentity)), newKeys=new Set(next.map(slotIdentity));
 const oldPassives=new Set(parent?.natural??[]), nextPassives=new Set(c.natural);
 return {
  added:next.filter(s=>!oldKeys.has(slotIdentity(s))),
  removed:prev.filter(s=>!newKeys.has(slotIdentity(s))),
  inherited:next.filter(s=>oldKeys.has(slotIdentity(s))),
  newPassives:[...nextPassives].filter(id=>!oldPassives.has(id)),
  removedPassives:[...oldPassives].filter(id=>!nextPassives.has(id)),
  inheritedPassives:[...nextPassives].filter(id=>oldPassives.has(id))
 };
}
function compactKeys(c,weapon=''){
 function item(g){
  const allowed=s=>!weapon||!s.weapons?.length||s.weapons.includes(weapon);
  const tap=g.tap.filter(allowed),hold=g.hold.filter(allowed);
  const choices=[...tap.map(s=>[s,'Tap']),...hold.map(s=>[s,'Hold'])];
  if(!choices.length)return '';
  const label=choices.map(([s,mode])=>mode+' '+(s.label??name(s.id))+(s.weapons?.length?' ('+s.weapons.join('/')+')':'')).join(' · ');
  const seen=new Set();
  const icons=choices.map(([s])=>s.sequenceIds?.[0]??s.id).filter(id=>id&&!seen.has(id)&&seen.add(id)).map(id=>icon(id)).join('');
  const kind=hold.length&&tap.length?'Tap / Hold':hold.length?'Hold':tap.length>1&&tap.every(s=>s.weapons?.length)?'By weapon':tap.length>1?'By charges':'';
  const caption=kind||(choices[0][0].label??name(choices[0][0].id));
  return '<div class="mini-key" title="'+e(label)+'"><kbd>'+e(g.key)+'</kbd><div class="mini-icons">'+icons+'</div><small>'+e(caption)+'</small></div>';
 }
 const main=c.bar.slice(0,5).map(item).join(''),aux=c.bar.slice(5).map(item).join('');
 return (main?'<div class="mini-bar">'+main+'</div>':'')+(aux?'<div class="mini-bar mini-aux">'+aux+'</div>':'');
}
function compactBar(c, heading='<strong>Skill bar</strong>'){
 const bindingReview=c.unmappedBindingSkillIds?.length
  ?'<div class="note">Bindings require review. '+pills(c.unmappedBindingSkillIds)+'</div>':'';

 const selector=c.weapons.length>1?'<label class="stage-weapon-label">Weapon <select data-stage-weapon="'+c.id+'"><option value="">All</option>'+c.weapons.map(w=>'<option value="'+e(w)+'">'+e(w)+'</option>').join('')+'</select></label>':'';
 return '<div class="stage-kit"><div class="stage-kit-head">'+heading+selector+'</div>'+bindingReview+'<div class="compact-keys">'+compactKeys(c)+'</div><details class="stage-bar-full"><summary>Keys and conditions</summary><div class="stage-bar-detail">'+renderBar(c)+'</div></details></div>';
}
function talentName(c,id){
 const profiles=c.talentArmorVariants?.[id];
 if(c.id===100){
  if(id==='428')return '20% total song/dance MP reduction (10% natural)';
  if(id==='talent:elven-blade-discipline')return '+10% personal sword/blunt attack speed';
  if(id==='talent:silent-verse')return '25% less Song of Silence cooldown';
 }
 if(c.id===102&&id==='431')return '+100% of natural bow P.Atk contribution; range unchanged';
 return profiles?.length===1?profiles[0]+' Armor Mastery':name(id);
}
function talentMeta(c,id){
 const profiles=c.talentArmorVariants?.[id];
 if(c.id===100){
  if(id==='428')return '20% total song/dance MP reduction (10% natural)';
  if(id==='talent:elven-blade-discipline')return '+10% personal sword/blunt attack speed';
  if(id==='talent:silent-verse')return '25% less Song of Silence cooldown';
 }
 if(c.id===102&&id==='431')return '+100% of natural bow P.Atk contribution; range unchanged';
 return profiles?'+100% of natural P.Def contribution · '+profiles.join(' / '):null;
}
function stageHeader(c,tab='skills'){
 const subtitle=tab==='equipment'?[...c.weapons,...c.armor].join(' / '):tab==='skills'?c.weapons.join(' / '):'';
 return '<header class="stage-head"><div><h3>'+classLink(c,tab)+'</h3><small>Lv '+c.level+'–'+endLevel(c)+(subtitle?' · '+e(subtitle):'')+'</small></div>'+(tab==='equipment'?'<span class="stage-grade">'+gradeFor[c.level]+'</span>':'')+'</header>';
}
function itemStage(c,tab){
 if(!c.reviewed)return '';
 const isGear=tab==='equipment';
 const milestones=isGear?Object.keys(gradeFor).map(Number):D.tattoos.milestones.map(m=>m.level);
 const rows=milestones.filter(lv=>lv>=c.level&&lv<=endLevel(c)).map(lv=>'<div class="timeline-row" data-level="'+lv+'"><div class="level-heading"><span>Lv '+lv+'</span></div>'+(isGear?equipmentAt(c,gradeFor[lv]):tattooCards(c,lv))+'</div>').join('');
 return '<section class="timeline-stage item-stage">'+stageHeader(c,tab)+'<div class="timeline-body">'+rows+'</div></section>';
}
function timelineStage(c){
 if(!c.reviewed)return '';
 const {added,newPassives}=stageChanges(c);
 const slotMeta=s=>[s.key.startsWith('Hold ')?s.key:'Key '+s.key,s.weapons?.join(' / '),s.maxCharges!=null?(s.minCharges??0)+'–'+s.maxCharges+' charges':s.minCharges!=null?s.minCharges+'+ charges':null,s.talent?'If selected at Lv '+c.tier:null].filter(Boolean).join(' · ');
 const events=new Map();
 const event=lv=>{if(!events.has(lv))events.set(lv,{active:[],passive:[],gate:[],ranks:[],talents:[]});return events.get(lv)};
 const start=event(c.level);

 for(const s of added.filter(s=>!s.talent)){
  const acquisition=s.sequenceIds?' · Unlocks as '+s.sequenceName+' are learned':s.id&&sourceRankLevel(c,s.id)!=null?' · Source Lv '+sourceRankLevel(c,s.id):'';
  start.active.push(timelineCard('active',s.label??name(s.id),slotMeta(s)+acquisition,s.id,c.level,undefined,s.sequenceIds?.[0]??s.id));
 }
 for(const id of newPassives){
  start.passive.push(timelineCard('passive',name(id),(c.fallbacks.includes(String(id))?'Shared passive · 0 MP · no key':'Natural · no key')+(sourceRankLevel(c,id)!=null?' · Source Lv '+sourceRankLevel(c,id):''),id,c.level));
 }
 for(const row of rankEvents(c)){
  event(row.lv).ranks.push({...row,html:timelineCard(row.kind,name(row.id)+' · rank '+row.rank,'Original acquisition · Source Lv '+row.source,row.id,row.lv,row.rank)});
 }
 const tier=event(c.tier);
 for(const id of c.talents){const action=c.slots.find(s=>String(s.talent)===id);tier.talents.push(timelineCard('talent',talentName(c,id),action?slotMeta(action):talentMeta(c,id)||'Retained in build if selected',id,c.tier));}

 const rows=[...events].sort((a,b)=>a[0]-b[0]).map(([lv,g])=>{
  const lanes=(act,pas)=>'<div class="timeline-lanes"><div class="timeline-lane active-lane">'+act.join('')+'</div><div class="timeline-lane passive-lane">'+pas.join('')+'</div></div>';
  const onlyRanks=!g.gate.length&&!g.active.length&&!g.passive.length&&!g.talents.length;
  if(onlyRanks&&!g.ranks.length)return '';
  return '<div class="timeline-row'+(onlyRanks?' reference-only-row':'')+'" data-level="'+lv+'"><div class="level-heading"><span>Lv '+lv+'</span></div>'+
   (g.gate.length?'<div class="timeline-event gate-event">'+g.gate.join('')+'</div>':'')+
   (g.active.length||g.passive.length?lanes(g.active,g.passive):'')+
   (g.talents.length?'<div class="talent-choice"><strong>Choose 1 of '+g.talents.length+'</strong><div class="timeline-talent-options">'+g.talents.join('')+'</div></div>':'')+
   (g.ranks.length?'<div class="reference-ranks"><div class="rank-caption">Projected skill ranks</div>'+lanes(g.ranks.filter(r=>r.kind==='active').map(r=>r.html),g.ranks.filter(r=>r.kind==='passive').map(r=>r.html))+'</div>':'')+'</div>';
 }).join('');
 return '<section class="timeline-stage">'+stageHeader(c,'skills')+
 compactBar(c)+'<div class="timeline-body"><div class="timeline-column-labels"><span>Active skills</span><span>Passive skills</span></div>'+rows+
 '</div></section>';
}
function branchTree(c,tab='skills'){
 const kids=children(c.id).filter(a=>a.reviewed);
 return '<div class="branch-node" data-branch-class="'+c.id+'">'+(tab==='skills'?timelineStage(c):itemStage(c,tab))+(kids.length?'<div class="branch-children '+(c.level===1?'first-branches':'deeper-branches')+'">'+kids.map(k=>branchTree(k,tab)).join('')+'</div>':'')+'</div>';
}
function rankControl(){return '<div class="atlas-controls rank-control"><label for="rankVisibility">Skill timeline</label><select id="rankVisibility"><option value="new" '+(!showSourceRanks?'selected':'')+'>New / changed skills & talents</option><option value="ranks" '+(showSourceRanks?'selected':'')+'>Include projected rank progression</option></select><span>Optional: shows original skill ranks projected onto match levels. These are reference estimates, not confirmed MOBA upgrades.</span></div>'}
function overview(tab='skills'){
 let html='<section class="atlas-heading"><div><h1>Class progression</h1></div>'+(tab==='skills'?'<div class="timeline-legend"><span class="legend-dot active">Active</span><span class="legend-dot passive">Passive</span><span class="legend-dot talent">Talent</span></div>':'')+'</section>'+tabNav(tab,'#classes');
 if(tab==='skills')html+=rankControl();
 const roots=sorted.filter(c=>c.reviewed&&c.parent===null).sort((a,b)=>a.id-b.id);
 for(const [i,c] of roots.entries()){
  const options=children(c.id).filter(x=>x.reviewed);
  const selected=branchSelections.get(c.id)??'';
  html+='<details class="atlas-family" data-family-id="'+c.id+'" '+((familyOpen.get(c.id)??(i===0))?'open':'')+'><summary><strong>'+e(c.name)+'</strong><span>'+e(races[c.race])+' · class lineage</span></summary><div class="atlas-family-controls"><label>Compare evolutions <select data-family-branch="'+c.id+'"><option value="">All</option>'+options.map(x=>'<option value="'+x.id+'" '+(String(x.id)===selected?'selected':'')+'>'+e(x.name)+'</option>').join('')+'</select></label></div><div class="atlas-body">'+branchTree(c,tab)+'</div></details>';
 }
 html+='<h2>Other lineages</h2><p>Source catalog; match design not yet approved.</p><div class="race-grid">';
 for(const [id,label] of Object.entries(races)){
 const leaves=sorted.filter(c=>c.race===id&&!c.reviewed&&!children(c.id).length);
 if(leaves.length)html+='<section class="race-card"><h3>'+label+'</h3>'+leaves.map(c=>'<div class="route">'+c.ancestry.map((k,i)=>{const a=cls(k);return (i?'<span class="arrow">›</span>':'')+classLink(a)}).join('')+'</div>').join('')+'</section>';
 }
 return html+'</div>';
}
function pills(ids){return '<div class="pills">'+ids.map(id=>skillLink(id,'pill'+(P.fallbacks[id]&&!laterNaturalDesign(id)?' fallback':''))).join('')+'</div>'}
function rankTable(rows){
 const grouped={};
 for(const [id,rank,level] of rows){const k=id+'|'+level;(grouped[k]??={id,level,ranks:[]}).ranks.push(rank)}
 const values=Object.values(grouped).sort((a,b)=>a.level-b.level||name(a.id).localeCompare(name(b.id)));
 if(!values.length)return '<p>No direct acquisitions recorded.</p>';
 return '<div class="table-scroll"><table><thead><tr><th>Source level</th><th>Skill</th><th>Ranks</th></tr></thead><tbody>'+values.map(r=>'<tr><td>'+r.level+'</td><td>'+skillLink(r.id)+'</td><td>'+r.ranks.join(', ')+'</td></tr>').join('')+'</tbody></table></div>';
}
function renderBar(c,weapon=''){
 function mode(group,kind){
  const variants=group[kind].filter(s=>!weapon||!s.weapons?.length||s.weapons.includes(weapon));
  if(!variants.length)return '';
  return '<div class="bar-mode"><span class="mode-label">'+(kind==='tap'?'Tap':'Hold')+'</span>'+variants.map(s=>{
   if(s.sequenceIds){
    const members=s.sequenceIds.map(id=>'<li>'+icon(id)+skillLink(id)+'</li>').join('');
    return '<div class="bar-variant dance-group"><strong>'+e(s.label)+'</strong><small>Includes '+e(s.sequenceName)+' as they are learned.</small><ul>'+members+'</ul></div>';
   }
   const charges=s.minCharges!=null||s.maxCharges!=null?(s.maxCharges==null?s.minCharges+'+ charges':s.minCharges===s.maxCharges?s.minCharges+' charges':(s.minCharges??0)+'–'+s.maxCharges+' charges'):null;
   const detail=[s.weapons?.length?'Weapon: '+s.weapons.join(' / '):null,charges,s.talent?'Requires selected talent':null,s.exclusiveBuffGroup==='focus'?'Exclusive focus stance':null,c.id===100&&s.id===407?'Evolves Sword Symphony: area damage and speed debuffs. Composite tuning pending.':null].filter(Boolean).join(' · ');
   return '<div class="bar-variant">'+icon(s.id)+(s.id?(s.label&&s.label!==name(s.id)?'<a href="#skill/'+encodeURIComponent(s.id)+'">'+e(s.label)+'</a>':skillLink(s.id)):'<strong>'+e(s.label)+'</strong>')+(detail?'<small>'+e(detail)+'</small>':'')+'</div>';
  }).join('')+'</div>';
 }
 function group(g){
  const modes=mode(g,'tap')+mode(g,'hold');
  return modes?'<section class="slot"><header><span class="key">'+e(g.key)+'</span></header>'+modes+'</section>':'';
 }
 const main=c.bar.slice(0,5).map(group).join(''),aux=c.bar.slice(5).map(group).join('');
 const performance=c.slots.some(s=>s.sequenceIds)&&D.performanceCast?.continuousSegmentedCast;
 const castNote=performance?'<p>Groups cast learned skills in acquisition order. Each completed segment spends MP and buffs allies in range. Interrupting the cast preserves completed buffs.</p>':'';
 return (main?'<div class="slot-grid main-bar">'+main+'</div>':'')+(aux?'<h3 class="bar-heading">Auxiliary keys</h3><div class="slot-grid aux-bar">'+aux+'</div>':'')+castNote;

}
function classPage(c,tab='skills'){
 const path=c.ancestry.map(k=>classLink(cls(k),tab)).join(' <span>›</span> ');
 let html='<div class="crumb">'+path+'</div>'+hero(c.name,(races[c.race]||c.race)+' · '+(c.reviewed?'Reviewed design progression and approved reconciliations.':'Source tree; MOBA design for this class has not been reviewed.'),'<div class="actions">'+suggestion('Design: '+c.name,'Class #'+c.id+' — '+c.name+'\nSuggested change:\nRationale:')+'</div>','Class '+c.id)+status(c);
 const next=children(c.id);
 if(c.reviewed){
  html+=tabNav(tab,'#class/'+c.id);
  if(tab!=='skills')return html+'<div class="timeline-route">'+c.ancestry.map(k=>itemStage(cls(k),tab)).join('')+'</div>'+(next.length?'<h2>Next classes</h2><div class="pills">'+next.map(a=>classLink(a,tab)).join('')+'</div>':'');
  html+='<nav class="class-sections" aria-label="Class sections">'+[['class-kit','Skill bar'],['class-talents','Talents'],['class-passives','Passives'],['class-timeline','Timeline']].map(([id,label])=>'<button type="button" data-jump="'+id+'">'+label+'</button>').join('')+'</nav>';
  html+='<section id="class-kit" class="class-section"><div id="classBar">'+compactBar(c,'<h2>Skill bar</h2>')+'</div></section>';
  if(c.cubics?.length)html+='<h3>Automatic cubics</h3><p>Granted by the class. Each cubic uses its own proc timer.</p><div class="pills">'+c.cubics.map(id=>'<span class="pill">'+icon(id)+skillLink(id)+'</span>').join('')+'</div>';
  html+='<section id="class-talents" class="class-section"><h2>Build talents</h2><div class="talent-route">';
  for(const k of c.ancestry){const a=cls(k);if(a.level===1)continue;html+='<div class="talent-tier"><span>Lv '+a.tier+' · '+e(a.name)+'</span><small>Choose one option</small><div class="talent-options">'+a.talents.map(id=>'<div class="talent-option">'+icon(id)+'<a href="#skill/'+encodeURIComponent(id)+'">'+e(talentName(a,id))+'</a>'+(talentMeta(a,id)?'<small>'+e(talentMeta(a,id))+'</small>':cardMetrics(id,'talent'))+'</div>').join('')+'</div></div>'}
  html+='</div></section>';
  html+='<section id="class-passives" class="class-section"><h2>Natural passives</h2><p>Resolved class passive records. Source acquisition does not imply an automatic grant.</p>'+pills([...new Set(c.natural)].filter(id=>!c.fallbacks.includes(id)));
  if(c.fallbacks.length){
   const natural=c.fallbacks.filter(id=>P.fallbacks[id]?.gate==='natural'), selected=c.fallbacks.filter(id=>P.fallbacks[id]?.gate!=='natural');
   html+='<h3>Shared passives</h3><p>Zero MP and no input. Only explicitly approved skill/provider pairs suppress a passive; equipment, talent and rank conditions still apply.</p>'+
   (natural.length?'<h4>Natural</h4>'+pills(natural):'')+(selected.length?'<h4>Require talent selection</h4>'+pills(selected):'')+'<p><a href="#buffs">View approved stacking rules →</a></p>';
  }
  html+='</section>';
  if(next.length)html+='<h2>Next classes</h2><div class="pills">'+next.map(a=>'<a class="pill" href="#class/'+a.id+'">'+e(a.name)+'</a>').join('')+'</div>';
  html+='<section id="class-timeline" class="class-section"><h2>Build timeline</h2>'+rankControl()+'<div class="timeline-route">'+c.ancestry.map(k=>timelineStage(cls(k))).join('')+'</div></section>';
 }else{html+='<div class="note">No talents, slots, match levels or grants are inferred. Only source acquisition data is shown below.</div>'}
 html+='<h2>Original acquisition by stage</h2><p>Source levels, not MOBA match levels. Expand ancestors to inspect their contributions.</p>';
 for(const k of c.ancestry){const a=cls(k);html+='<details class="family" '+(a.id===c.id?'open':'')+'><summary>'+e(a.name)+' · '+a.sourceRows.length+' records</summary>'+rankTable(a.sourceRows)+'</details>'}
 return html;
}
const scopes={approved_reviewed:'Converted · reviewed design',already_passive_suppression_only:'Selected passive · reviewed design',source_policy_only:'Source policy · no grant'};
const policyScope=id=>laterNaturalDesign(id)?'Natural passive · reviewed design':scopes[P.fallbacks[id]?.designScope];
function stackingSummary(id){
 const policy=P.rules.suppressionPairPolicy;
 const suppressed=policy.approvedExactPairs.filter(pair=>String(pair.passive)===String(id));
 const stacked=policy.stackedPairs.filter(pair=>String(pair.passive)===String(id));
 return [...suppressed.map(pair=>'Suppressed only by '+name(pair.provider)+' ('+pair.provider+').'),
         ...stacked.map(pair=>'Stacks with '+name(pair.provider)+' ('+pair.provider+').')].join(' ')||'Other provider interactions require individual review.';
}
function magnitude(f){
 const m=f.magnitude;
 if(m.canonicalRef){
  const v=D.passiveConversions.approvedMagnitudes[String(f.sourceId)];
  if(v?.accuracy)return '+'+v.accuracy+' Accuracy';
  if(v?.criticalDamageFlat)return '+'+v.criticalDamageFlat.join(' / ')+' basic-attack critical damage (flat)';
  if(v?.darkResistancePercent)return v.darkResistancePercent.join(' / ')+'% Dark resistance';
 }
 return m.ranks?m.ranks.join(' / ')+' · '+m.unit:m.rankMultiplier?'×'+m.rankMultiplier+' of original ranks · '+m.unit:m.stunRanks?'Stun '+m.stunRanks.join(' / ')+'%; Sleep '+m.sleepRanks.join(' / ')+'%':JSON.stringify(m);
}
function buffs(){
 const pairs=P.rules.suppressionPairPolicy;
 let html=hero('Shared buffs','Only explicitly approved skill/provider pairs suppress a passive. Shared stats do not establish a nonstack rule.','<a class="button" href="'+REPO+'/blob/main/Design/docs/design/self-buff-families.md">Specification ↗</a>','#'+pairs.decision+' · Current stacking rules');
 html+='<div class="stats"><div class="stat"><strong>'+P.counts.newReviewedFallbacks+'</strong><span>Reviewed policy conversions</span></div><div class="stat"><strong>'+pairs.approvedExactPairs.length+'</strong><span>Confirmed suppression pairs</span></div><div class="stat"><strong>'+P.rules.provenanceAudit.sourceOnlyUnapprovedReductionProposals.length+'</strong><span>Unapproved reduction proposals</span></div></div><h2>Approved interactions</h2><ul>'+pairs.approvedExactPairs.map(pair=>'<li>'+skillLink(pair.passive)+' is suppressed only by active '+skillLink(pair.provider)+'.</li>').join('')+pairs.stackedPairs.map(pair=>'<li>'+skillLink(pair.passive)+' stacks with '+skillLink(pair.provider)+'.</li>').join('')+'</ul><p>When a confirmed suppressing buff expires, the eligible passive resumes. Other interactions require individual source and approval review; no strongest-effect selection follows from a shared family.</p><h2>Conversions and source audit</h2><p>Provider references below are source evidence. They do not add suppression pairs or grant a source-only skill.</p><div class="table-scroll"><table><thead><tr><th>Self buff</th><th>Magnitude</th><th>Source family / provider references</th><th>Current scope / stacking</th></tr></thead><tbody>';
 for(const [id,f] of Object.entries(P.fallbacks).sort((a,b)=>Object.keys(scopes).indexOf(a[1].designScope)-Object.keys(scopes).indexOf(b[1].designScope))){
 const fs=(Array.isArray(f.family)?f.family:(f.families||[f.family])).filter(Boolean);
 html+='<tr><td>'+skillLink(id)+'<br><small>'+e(f.gate)+'</small></td><td>'+e(magnitude(f))+(f.designScope==='source_policy_only'&&!laterNaturalDesign(id)?'<br><small>Unapproved proposal</small>':'')+'</td><td>'+fs.map(k=>e(P.families[k]?.label??k)+'<br><small>'+ (P.families[k]?.providers??[]).map(p=>skillLink(p.sourceId)).join(' · ')+'</small>').join('<br>')+'</td><td><span class="tag '+(f.designScope==='source_policy_only'&&!laterNaturalDesign(id)?'warn':'ok')+'">'+e(policyScope(id))+'</span><br><small>'+e(stackingSummary(id))+'</small></td></tr>';
 }
 html+='</tbody></table></div><h2>Full audit</h2><p>'+P.counts.selfAndTargetableCandidates+' source candidates; no automatic new grants.</p><div class="table-scroll"><table><thead><tr><th>Skill</th><th>Disposition</th><th>Rationale</th></tr></thead><tbody>'+P.sourceInventory.map(v=>'<tr><td>'+skillLink(v.sourceId)+'</td><td>'+e(({fallback:'Fallback',retain_unique:'Preserve identity',excluded:'Excluded',targetable_not_self_only:'External target'})[v.disposition]||v.disposition)+'</td><td>'+e(v.reason)+'</td></tr>').join('')+'</tbody></table></div>';
 return html;
}
function skillPage(id){
 const s=S[id];if(!s)return hero('Skill not found','Return to the catalog.');
 const f=P.fallbacks[id], inv=P.sourceInventory.find(v=>String(v.sourceId)===id);
 const directly=sorted.filter(c=>c.sourceRows.some(r=>String(r[0])===id));
 const talents=sorted.filter(c=>c.reviewed&&c.talents.includes(id));
 const actions=sorted.filter(c=>c.reviewed&&c.slots.some(s=>String(s.id)===id));
 const natural=resolvedNaturalClasses(id);
 let html=hero(s.name,'Identity '+id+' · definition shared across classes.',suggestion('Skill: '+s.name,'Skill '+id+' — '+s.name+'\nSuggested change:\nRationale:'),'Skill');
 if(f){
  const currentNatural=laterNaturalDesign(id), sourceOnly=f.designScope==='source_policy_only'&&!currentNatural;
  html+='<div class="panel"><span class="tag '+(sourceOnly?'warn':'ok')+'">'+e(policyScope(id))+'</span><h2>'+e(magnitude(f))+'</h2><p>'+e(currentNatural?f.provenance:f.reason)+'</p><p>Gate: '+e(f.gate)+(sourceOnly?' · no approved grant':' · 0 MP · no action')+'.</p><p>'+e(stackingSummary(id))+'</p><a href="#buffs">Stacking rules and source audit</a></div>';
 }
 else if(inv)html+='<details class="family"><summary>Historical source audit</summary><p>This source classification may predate approved adaptations. Current approved design and resolved class records take precedence.</p><p>'+e(inv.reason)+'</p></details>';
 const approved=approvedEffect(id);
 if(approved&&!f)html+='<div class="panel"><span class="tag ok">Approved design</span><p>'+e(approved)+'</p></div>';
 const ranks=D.sourceStats?.[id]??{};
 if(Object.keys(ranks).length){
  html+='<h2>Original values by rank</h2><p>C6 reference; power is not final damage. Does not override conversions, approved adjustments or match balance.</p><div class="table-scroll"><table><thead><tr><th>Rank</th><th>Power / MP / cooldown</th><th>Stat operations</th></tr></thead><tbody>'+Object.keys(ranks).map(rank=>'<tr><td>'+e(rank)+'</td><td>'+e(sourceMetrics(id,rank,'active')||'—')+'</td><td>'+e(sourceMetrics(id,rank,'passive')||'—')+'</td></tr>').join('')+'</tbody></table></div>';
 }
 if(s.design)html+='<div class="panel"><h3>Design specialization</h3><p>'+e(s.design.canonicalRef||s.design.kind||'Shared talent recorded in reconciliations.')+'</p>'+talents.filter(c=>c.talentArmorVariants?.[id]).map(c=>'<p>'+e(c.name)+' · '+e(talentMeta(c,id))+'</p>').join('')+'</div>';
 for(const [k,desc] of Object.entries(s.description||{}))html+='<details class="family"><summary>'+e(k)+' · historical legacy description</summary><p>Historical record; may contain superseded inputs, effects or stacking rules. Current approved design and resolved class records take precedence.</p><p>'+e(desc)+'</p></details>';
 function links(title,arr){return '<h2>'+title+'</h2>'+(arr.length?'<div class="pills">'+arr.map(c=>'<a class="pill" href="#class/'+c.id+'">'+e(c.name)+'</a>').join('')+'</div>':'<p>No records in this category.</p>')}
 html+=links('Reviewed talent choices',talents)+links('Reference skill bar',actions)+links('Recorded natural passives',natural)+links('Direct source acquisition',directly);
 return html;
}
function skills(){
 return hero('Skill catalog','Identities are shared by ID; unique specializations have a design key.')+'<input id="skillSearch" class="search-wide" type="search" aria-label="Filter catalog" placeholder="Skill name or ID"><div id="skillResults"></div>';
}
function renderSkillList(){
 const result=document.querySelector('#skillResults'), input=document.querySelector('#skillSearch');if(!result||!input)return;
 const q=input.value.trim().toLowerCase();
 const items=Object.entries(S).filter(([id,s])=>(id+' '+s.name+' '+(s.aliases||[]).join(' ')).toLowerCase().includes(q)).sort((a,b)=>a[1].name.localeCompare(b[1].name));
 result.innerHTML='<p>'+items.length+' identities</p><div class="table-scroll"><table><thead><tr><th>ID</th><th>Skill</th><th>Design rule</th></tr></thead><tbody>'+items.map(([id,s])=>'<tr><td>'+e(id)+'</td><td>'+skillLink(id)+'</td><td>'+e(P.fallbacks[id]?policyScope(id):s.design?'Design specialization':'See class and acquisition')+'</td></tr>').join('')+'</tbody></table></div>';
}
function rules(){
 return hero('Rules and decisions','Shared architecture, history and technical references.')+'<div class="race-grid">'+[
 ['Principles','docs/design/principles.md','Core design rules.'],['Decision history','docs/history/decisions.md','Record of approvals and revisions.'],['Shared rules','Shared/global-design-rules.json','Canonical precedence rules.'],['Fighter reconciliation','Shared/fighter-reconciliation-rules.json','Approved talents and exclusions.'],['Balance','docs/balance/backlog.md','Pending tuning and future validation.'],['Handoff','docs/maintenance/handoff.md','Design continuation and implementation scope.'],['File map','docs/maintenance/path-map.json','Migrated paths.'],['Equipment','fighter-gear.tsv','Preserved reference catalog.']
 ].map(([title,path,desc])=>'<article class="panel"><h3><a href="'+REPO+'/blob/main/Design/'+path+'">'+title+' ↗</a></h3><p>'+desc+'</p></article>').join('')+'</div>';
}
function applyBranchSelection(select){
 const family=Number(select.dataset.familyBranch), selected=select.value;
 branchSelections.set(family,selected);
 const group=select.closest('.atlas-family').querySelector('.first-branches');
 if(!group)return;
 group.classList.toggle('is-focused',Boolean(selected));
 for(const node of group.children)node.hidden=Boolean(selected)&&node.dataset.branchClass!==selected;
}
function render(){
 const [section,id]=current();
 document.body.classList.toggle('atlas-view',section==='classes');
 for(const a of document.querySelectorAll('.top nav a')){const active=a.getAttribute('href')==='#'+(section==='class'?'classes':section==='skill'?'skills':section);if(active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}
 root.innerHTML=section==='class'&&C[id]?classPage(C[id],activeTab()):section==='skill'?skillPage(id):section==='skills'?skills():section==='buffs'?buffs():section==='rules'?rules():overview(activeTab());
 document.body.classList.toggle('hide-source-ranks',!showSourceRanks);
 const rankVisibility=document.querySelector('#rankVisibility');
 if(rankVisibility)rankVisibility.addEventListener('change',()=>{showSourceRanks=rankVisibility.value==='ranks';document.body.classList.toggle('hide-source-ranks',!showSourceRanks)});
 for(const select of document.querySelectorAll('[data-stage-weapon]'))select.addEventListener('change',()=>{
  const c=cls(select.dataset.stageWeapon), kit=select.closest('.stage-kit');
  kit.querySelector('.compact-keys').innerHTML=compactKeys(c,select.value);
  kit.querySelector('.stage-bar-detail').innerHTML=renderBar(c,select.value);
 });
 for(const family of document.querySelectorAll('[data-family-id]'))family.addEventListener('toggle',()=>familyOpen.set(Number(family.dataset.familyId),family.open));
 for(const select of document.querySelectorAll('[data-family-branch]')){applyBranchSelection(select);select.addEventListener('change',()=>applyBranchSelection(select))}
 for(const button of document.querySelectorAll('[data-jump]'))button.addEventListener('click',()=>document.getElementById(button.dataset.jump)?.scrollIntoView({behavior:'smooth',block:'start'}));
 if(section==='skills'){renderSkillList();document.querySelector('#skillSearch').addEventListener('input',renderSkillList)}
 showTree();window.scrollTo(0,0);
}
let navigationOpen=true;
const navToggle=document.querySelector('#toggleClasses');
function setNavigation(open){
 navigationOpen=open;
 document.body.classList.toggle('navigation-hidden',!open);
 navToggle.setAttribute('aria-expanded',String(open));
}
navToggle.addEventListener('click',()=>setNavigation(!navigationOpen));
search.addEventListener('input',showTree);
for(const b of document.querySelectorAll('[data-filter]'))b.addEventListener('click',()=>{filter=b.dataset.filter;for(const a of document.querySelectorAll('[data-filter]'))a.setAttribute('aria-pressed',String(a===b));showTree()});
window.addEventListener('hashchange',render);render();
