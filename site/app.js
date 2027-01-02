'use strict';
const D=window.DESIGN, C=D.classes, S=D.skills, P=D.policy;
const root=document.querySelector('main'), tree=document.querySelector('#tree'), search=document.querySelector('#search');
const races={HUMAN:'Human',ELF:'Elf',DARK_ELF:'Dark Elf',ORC:'Orc',DWARF:'Dwarf'};
const raceEmblem=c=>'<span class="storm-emblem" data-race="'+e(c.race)+'" aria-hidden="true"></span>';
const e=v=>String(v??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
const cls=k=>C[String(k)];
const name=k=>S[String(k)]?.name??'Skill #'+k;
const icon=(id,kind='skills')=>D.icons?.[kind]?.includes(String(id))?'<img class="game-icon" src="icons/'+kind+'/'+encodeURIComponent(id)+'.png" alt="" loading="lazy" width="48" height="48">':'';
const skillLink=(id,extra='')=>'<a '+(extra?'class="'+extra+'" ':'')+'href="#skill/'+encodeURIComponent(id)+'">'+e(name(id))+'</a>';
const classLink=(c,tab=activeTab())=>'<a href="'+classHref(c,tab)+'">'+e(c.name)+'</a>';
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
const familyOpen=new Map();
const branchSelections=new Map();
function showTree(){
 const q=search.value.trim().toLowerCase(), [section,sel]=current();
 let h='';
 function render(c,depth){
  if(c.reviewed&&(!q||c.name.toLowerCase().includes(q)))h+='<a class="tree-link '+(c.reviewed?'review':'')+'" style="padding-left:'+Math.min(8+depth*13,58)+'px" '+(section==='class'&&String(c.id)===sel?'aria-current="page"':'')+' href="'+classHref(c)+'"><span class="dot"></span>'+e(c.name)+'</a>';
  for(const k of children(c.id))render(k,depth+1);
 }
 for(const [id,label] of Object.entries(races)){
  const before=h.length;h+='<div class="race">'+label+'</div>';const after=h.length;
  for(const c of sorted.filter(c=>c.race===id&&c.parent===null))render(c,0);
  if(after===h.length)h=h.slice(0,before);
 }
 if(q){const ss=Object.entries(S).filter(([id,s])=>s.playable&&s.name.toLowerCase().includes(q)).slice(0,20);if(ss.length)h+='<div class="race">Skills</div>'+ss.map(([id,s])=>'<a class="tree-link" href="#skill/'+encodeURIComponent(id)+'">'+e(s.name)+'</a>').join('')}
 tree.innerHTML=h||'<p>No results.</p>';
}
function hero(title,desc,extra='',eyebrow='Player guide'){
 return '<section class="hero"><div class="eyebrow">'+e(eyebrow)+'</div><div class="header-line"><h1>'+e(title)+'</h1>'+extra+'</div><p class="lead">'+e(desc)+'</p></section>';
}
const gradeFor={1:'NG',10:'D',20:'C',30:'B',35:'A',40:'S'};
function slotIdentity(s){return JSON.stringify([s.key,s.id??s.label,s.weapons??[],s.minCharges,s.maxCharges,s.talent,s.sequenceIds??[]])}
const numberFormat=n=>Number(n).toLocaleString('en-US',{maximumFractionDigits:3});
const STAT_LABELS={
 pAtk:'Physical attack',pDef:'Physical defense',mAtk:'Magic attack',mDef:'Magic defense',
 rEvas:'Evasion',rCrit:'Critical hit chance',cAtk:'Critical hit damage',cAtkAdd:'Critical hit damage',
 regHp:'Health regeneration',regMp:'Mana regeneration',maxHp:'Maximum health',maxMp:'Maximum mana',
 maxCp:'Maximum combat points',accCombat:'Accuracy',runSpd:'Movement speed',pAtkSpd:'Attack speed',
 mAtkSpd:'Casting speed',pAtkRange:'Basic attack range',rShld:'Shield block chance',sDef:'Shield defense',
 atkCountMax:'Maximum targets hit',reflectDam:'Damage reflected',absorbDam:'Damage returned as health',
 blowRate:'Blow success chance',bowWpnVuln:'Bow damage taken',critVuln:'Critical hit vulnerability',
 rootVuln:'Root vulnerability',sleepVuln:'Sleep vulnerability',stunVuln:'Stun vulnerability',
 paralyzeVuln:'Paralysis vulnerability',cancelVuln:'Buff removal vulnerability',darkVuln:'Dark damage vulnerability',
 derangementVuln:'Mental effect vulnerability',bleedVuln:'Bleed vulnerability',poisonVuln:'Poison vulnerability',
 skillMastery:'Skill mastery',DanceMpConsumeRate:'Song and dance mana cost',pReuse:'Physical skill cooldown'
};
const friendlyText=s=>String(s??'').replace(/P\.Atk\b/g,'Physical attack').replace(/P\.Def\b/g,'Physical defense').replace(/M\.Atk\b/g,'Magic attack').replace(/M\.Def\b/g,'Magic defense').replace(/Atk\. Spd\./g,'Attack speed').replace(/Crit\. Rate/g,'Critical hit chance').replace(/Critical Rate/g,'Critical hit chance').replace(/\bMP\b/g,'mana').replace(/\bHP\b/g,'health');
function friendlyUnit(unit){
 const labels={'percent P.Atk':'% Physical attack','percent P.Def':'% Physical defense',
 'percent M.Def':'% Magic defense','percent bow physical attack speed':'% Bow attack speed',
 'flat movement speed':' Movement speed','percent physical skill MP cost reduction':'% less physical skill mana cost',
 'percent physical reuse reduction':'% shorter physical skill cooldown'};
 return labels[unit]??(' '+friendlyText(unit));
}
function effectText(o){
 const labels=STAT_LABELS[o.stat];if(!labels)return '';
 const v=Number(o.value);if(!Number.isFinite(v))return '';
 const signed=n=>(n>=0?'+':'−')+numberFormat(Math.abs(n));
 if((o.operation==='mul'&&v===1)||(o.operation!=='mul'&&v===0))return '';
 const amount=o.operation==='mul'?signed((v-1)*100)+'%':o.operation==='basemul'?signed(v*100)+'% of base':
  o.operation==='sub'?'−'+numberFormat(v):o.operation==='add'?signed(v):numberFormat(v);
 return amount+' '+labels+(o.condition?' ('+o.condition+')':'');
}
function approvedEffect(id,rank){
 const v=D.passiveConversions.approvedMagnitudes[String(id)];
 const f=P.fallbacks[String(id)];
 const range=values=>rank&&values[rank-1]!=null?numberFormat(values[rank-1]):values.map(numberFormat).join(' / ');
 if(v){
  if(v.accuracy!=null)return '+'+v.accuracy+' Accuracy';
  if(v.criticalDamageFlat)return '+'+range(v.criticalDamageFlat)+' Basic attack critical damage';
  if(v.darkResistancePercent)return '+'+range(v.darkResistancePercent)+'% Dark resistance';
  if(v.flatPDefRanks)return '+'+range(v.flatPDefRanks)+' Physical defense · ×'+numberFormat(v.shieldBlockChanceMultiplier)+' block chance';
  if(v.additionalShieldDefenseEndpoints)return '+'+v.additionalShieldDefenseEndpoints.map(numberFormat).join('–')+' additional shield defense · upgrades Guard Stance';
 }
 if(f&&(f.designScope==='approved_reviewed'||laterNaturalDesign(id))){
  const m=f.magnitude;
  if(m.ranks)return range(m.ranks)+friendlyUnit(m.unit);
  return null;
 }
 return null;
}
function sourceMetrics(id,rank,kind,compact=false){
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
  const parts=[value('power')!==null?'Power '+value('power'):null,value('mp')!==null?'Mana '+value('mp'):null,
   all.some(r=>r.mpInitial>0)?'Initial mana '+value('mpInitial'):null,all.some(r=>r.levelOneTotalMana!=null)?'Level 1 total mana '+value('levelOneTotalMana'):null,all.some(r=>r.hp>0)?'Health cost '+value('hp'):null,
   !compact&&value('reuseMs',1000)!==null?'Cooldown '+value('reuseMs',1000)+'s':null,
   !compact&&value('hitMs',1000)!==null?'Cast '+value('hitMs',1000)+'s':null,
   !compact&&value('durationSeconds')!==null?'Duration '+value('durationSeconds')+'s':null];
  return parts.filter(Boolean).join(' · ');
 }
 return (selected?.effects??all[0]?.effects??[]).map(effectText).filter(Boolean).join(' · ');
}
function cardMetrics(id,kind,rank){
 if(!id)return '';
 const approved=approvedEffect(id,rank);
 const metric=approved||sourceMetrics(id,rank,kind==='talent'?'passive':kind,rank!=null);
 return metric?'<small class="metric '+(approved?'approved':'reference')+'">'+e(metric)+'</small>':'';
}
function timelineCard(kind,title,meta,id,level,rank,iconId=id){
 const compact=rank!=null;
 const label=id?'<a href="#skill/'+encodeURIComponent(id)+'">'+e(title)+'</a>':e(title);
 const metric=id?cardMetrics(id,kind,rank):'';
 return '<article class="timeline-card '+kind+(compact?' rank-update':' new-skill')+'" aria-label="'+e(title+(meta?' · '+meta:''))+'">'+
 icon(iconId)+'<div class="timeline-copy">'+
 (!compact?'<div class="event-meta"><span class="event-type">'+({active:'Active',passive:'Passive',talent:'Talent',gate:'Milestone'}[kind])+'</span></div>':'')+
 '<strong>'+label+(compact?'<span class="rank-chip">Rank '+rank+'</span>':'')+'</strong>'+
 (!compact&&meta?'<small>'+e(friendlyText(meta))+'</small>':'')+metric+'</div></article>';
}
const endLevel=c=>c.level===1?9:c.level===10?19:c.level===20?29:40;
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
function rankEvents(c){return c.rankEvents??[]}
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
  const mainId=choices[0][0].sequenceIds?.[0]??choices[0][0].id;
  const holdId=hold[0]?.sequenceIds?.[0]??hold[0]?.id;
  const hasHold=tap.length>0&&hold.length>0;
  const primary=icon(mainId);
  const alternate=hasHold&&holdId!==mainId?icon(holdId).replace('class="game-icon"','class="game-icon hold-preview"'):'';
  const kind=hasHold?'Tap / Hold':hold.length?'Hold':tap.length>1&&tap.every(s=>s.weapons?.length)?'By weapon':tap.length>1?'By charges':'';
  const caption=kind||(choices[0][0].label??name(choices[0][0].id));
  return '<div class="mini-key" data-hold="'+String(hold.length>0)+'" title="'+e(label)+'"><kbd><span>'+e(g.key)+'</span>'+(hold.length?'<i aria-hidden="true"></i>':'')+'</kbd><div class="mini-icons">'+primary+alternate+'</div><small>'+e(caption)+'</small></div>';
 }
 const main=c.bar.slice(0,5).map(item).join(''),aux=c.bar.slice(5).map(item).join('');
 return (aux?'<div class="mini-bar mini-aux">'+aux+'</div>':'')+(main?'<div class="mini-bar">'+main+'</div>':'');
}
function compactBar(c, heading='<strong>Skill bar</strong>'){
 const bindingReview=c.unmappedBindingSkillIds?.length
  ?'<div class="note">Controls not available yet. '+pills(c.unmappedBindingSkillIds)+'</div>':'';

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
 if(c.id===102&&id==='431')return '+100% of natural bow physical attack contribution; range unchanged';
 return profiles?.length===1?profiles[0]+' Armor Mastery':name(id);
}
function talentMeta(c,id){
 const profiles=c.talentArmorVariants?.[id];
 if(c.id===100){
  if(id==='428')return '20% total song/dance MP reduction (10% natural)';
  if(id==='talent:elven-blade-discipline')return '+10% personal sword/blunt attack speed';
  if(id==='talent:silent-verse')return '25% less Song of Silence cooldown';
 }
 if(c.id===102&&id==='431')return '+100% of natural bow physical attack contribution; range unchanged';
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
 const {added,newPassives,inheritedPassives}=stageChanges(c);
 const slotMeta=s=>[s.key.startsWith('Hold ')?s.key:'Key '+s.key,s.weapons?.join(' / '),s.maxCharges!=null?(s.minCharges??0)+'–'+s.maxCharges+' charges':s.minCharges!=null?s.minCharges+'+ charges':null,s.talent?'Choose the talent to unlock':null].filter(Boolean).join(' · ');
 const events=new Map();
 const event=lv=>{if(!events.has(lv))events.set(lv,{active:[],passive:[],ranks:[],talents:[]});return events.get(lv)};
 const start=event(c.level);
 for(const s of added.filter(s=>!s.talent))
  start.active.push(timelineCard('active',s.label??name(s.id),slotMeta(s)+(s.sequenceIds?' · '+s.sequenceName:'') ,s.id,c.level,undefined,s.sequenceIds?.[0]??s.id));
 for(const id of newPassives)start.passive.push(timelineCard('passive',name(id),'',id,c.level));
 const parent=c.parent==null?null:cls(c.parent);
 for(const id of c.cubics??[])if(!parent?.cubics?.includes(id))
  {const unlock=c.cubicUnlockLevels?.[String(id)]??c.level; event(unlock).passive.push(timelineCard('passive',name(id),'Automatic cubic',id,unlock));}
 for(const row of rankEvents(c))event(row.lv).ranks.push({...row,html:timelineCard(row.kind,name(row.id),'',row.id,row.lv,row.rank)});
 if(c.talents.length){
  const tier=event(c.tier);
  for(const id of c.talents){
   const action=c.slots.find(s=>String(s.talent)===id);
   tier.talents.push(timelineCard('talent',talentName(c,id),action?slotMeta(action):talentMeta(c,id)||'Choose one',id,c.tier));
  }
 }
 const inherited=inheritedPassives.length?'<div class="inherited-passives"><h4>Retained passives</h4><div class="retained-list">'+inheritedPassives.map(id=>'<a href="#skill/'+encodeURIComponent(id)+'">'+icon(id)+'<span>'+e(name(id))+'</span></a>').join('')+'</div></div>':'';
 const rows=[...events].sort((a,b)=>a[0]-b[0]).map(([lv,g])=>{
  const lanes=(act,pas)=>'<div class="timeline-lanes"><div class="timeline-lane active-lane">'+act.join('')+'</div><div class="timeline-lane passive-lane">'+pas.join('')+'</div></div>';
  if(!g.active.length&&!g.passive.length&&!g.talents.length&&!g.ranks.length&&!(lv===c.level&&inherited))return '';
  return '<div class="timeline-row" data-level="'+lv+'"><div class="level-heading"><span>Lv '+lv+'</span></div>'+
   (g.active.length||g.passive.length?lanes(g.active,g.passive):'')+
   (lv===c.level?inherited:'')+
   (g.talents.length?'<div class="talent-choice"><strong>Choose 1 of '+g.talents.length+'</strong><div class="timeline-talent-options">'+g.talents.join('')+'</div></div>':'')+
   (g.ranks.length?'<div class="rank-updates"><div class="rank-caption">Rank upgrades</div>'+lanes(g.ranks.filter(r=>r.kind==='active').map(r=>r.html),g.ranks.filter(r=>r.kind==='passive').map(r=>r.html))+'</div>':'')+'</div>';
 }).join('');
 return '<section class="timeline-stage">'+stageHeader(c,'skills')+compactBar(c)+
 '<div class="timeline-body"><div class="timeline-column-labels"><span>Active skills</span><span>Passive skills</span></div>'+rows+'</div></section>';
}
function branchTree(c,tab='skills'){
 const kids=children(c.id).filter(a=>a.reviewed);
 return '<div class="branch-node" data-branch-class="'+c.id+'">'+(tab==='skills'?timelineStage(c):itemStage(c,tab))+(kids.length?'<div class="branch-children '+(c.level===1?'first-branches':'deeper-branches')+'">'+kids.map(k=>branchTree(k,tab)).join('')+'</div>':'')+'</div>';
}
function rankNote(){return '<p class="rank-note">New skills are highlighted. Rank-up timing and numeric values may change during playtesting.</p>'}
function stickyNav(tab,base,sections=false){
 return '<div class="progression-nav">'+tabNav(tab,base)+(sections?'<nav class="class-sections" aria-label="Class sections"><button type="button" data-jump="class-kit">Skill bar</button><button type="button" data-jump="class-timeline">Timeline</button></nav>':'')+'</div>';
}
function overview(tab='skills'){
 let html='<section class="atlas-heading"><div><h1>Class progression</h1></div>'+(tab==='skills'?'<div class="timeline-legend"><span class="legend-dot active">Active</span><span class="legend-dot passive">Passive</span><span class="legend-dot talent">Talent</span></div>':'')+'</section>'+stickyNav(tab,'#classes');
 if(tab==='skills')html+=rankNote();
 const roots=sorted.filter(c=>c.reviewed&&c.parent===null).sort((a,b)=>a.id-b.id);
 for(const [i,c] of roots.entries()){
  const options=children(c.id).filter(x=>x.reviewed);
  const selected=branchSelections.get(c.id)??'';
  html+='<details class="atlas-family" data-family-id="'+c.id+'" '+((familyOpen.get(c.id)??(i===0))?'open':'')+'><summary>'+raceEmblem(c)+'<strong>'+e(c.name)+'</strong><span>'+e(races[c.race])+' · class lineage</span></summary><div class="atlas-family-controls"><label>Compare evolutions <select data-family-branch="'+c.id+'"><option value="">All</option>'+options.map(x=>'<option value="'+x.id+'" '+(String(x.id)===selected?'selected':'')+'>'+e(x.name)+'</option>').join('')+'</select></label></div><div class="atlas-body">'+branchTree(c,tab)+'</div></details>';
 }
 return html;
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
   const detail=[s.weapons?.length?'Weapon: '+s.weapons.join(' / '):null,charges,s.talent?'Requires selected talent':null,s.exclusiveBuffGroup==='focus'?'Exclusive focus stance':null,c.id===100&&s.id===407?'Evolves Sword Symphony: area damage and speed debuffs. ':null].filter(Boolean).join(' · ');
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
 if(!c?.reviewed)return hero('Class not available','Explore the available class progressions.');
 const path=c.ancestry.map(k=>classLink(cls(k),tab)).join(' <span>›</span> ');
 let html='<div class="crumb">'+path+'</div><div class="storm-class-hero">'+raceEmblem(c)+hero(c.name,(races[c.race]||c.race)+' · Level '+c.level+'–'+endLevel(c), '', 'Class progression')+'</div>';
 const next=children(c.id);
 html+=stickyNav(tab,'#class/'+c.id,tab==='skills');
 if(tab!=='skills')return html+'<div class="timeline-route">'+c.ancestry.map(k=>itemStage(cls(k),tab)).join('')+'</div>';
 html+='<section id="class-kit" class="class-section"><div id="classBar">'+compactBar(c,'<h2>Skill bar</h2>')+'</div></section>';
 html+='<section id="class-timeline" class="class-section"><h2>Timeline</h2>'+rankNote()+'<div class="timeline-route">'+c.ancestry.map(k=>timelineStage(cls(k))).join('')+'</div></section>';
 if(next.length)html+='<h2>Next classes</h2><div class="pills">'+next.map(a=>'<a class="pill" href="#class/'+a.id+'">'+e(a.name)+'</a>').join('')+'</div>';
 return html;
}
function pills(ids){return '<div class="pills">'+ids.map(id=>skillLink(id,'pill')).join('')+'</div>'}
function relatedSkill(id){return S[String(id)]?.playable?skillLink(id):e(name(id))}
function stackingSummary(id){
 const policy=P.rules.suppressionPairPolicy;
 const suppressed=policy.approvedExactPairs.filter(pair=>String(pair.passive)===String(id));
 const stacked=policy.stackedPairs.filter(pair=>String(pair.passive)===String(id));
 return [...suppressed.map(pair=>'Does not stack with '+name(pair.provider)+'. The passive resumes when the buff expires.'),
         ...stacked.map(pair=>'Stacks with '+name(pair.provider)+'.')].join(' ');
}
function buffs(){
 const pairs=P.rules.suppressionPairPolicy;
 return hero('Buffs','How buffs and passive bonuses interact.')+'<h2>Non-stacking effects</h2><ul class="buff-list">'+
 pairs.approvedExactPairs.map(pair=>'<li>'+icon(pair.passive)+relatedSkill(pair.passive)+'<span>Does not stack with '+relatedSkill(pair.provider)+'.</span></li>').join('')+
 '</ul><h2>Stacking effects</h2><ul class="buff-list">'+pairs.stackedPairs.map(pair=>'<li>'+icon(pair.passive)+relatedSkill(pair.passive)+'<span>Stacks with '+relatedSkill(pair.provider)+'.</span></li>').join('')+'</ul>';
}
const skillRoles=id=>{
 const actions=sorted.filter(c=>c.slots.some(s=>String(s.id)===id||s.sequenceIds?.map(String).includes(id)));
 const natural=resolvedNaturalClasses(id),talents=sorted.filter(c=>c.talents.includes(id)),cubics=sorted.filter(c=>c.cubics?.map(String).includes(id));
 return {actions,natural,talents,cubics};
};
const skillType=roles=>[roles.actions.length?'Active':null,roles.natural.length?'Passive':null,roles.talents.length?'Talent':null,roles.cubics.length?'Automatic cubic':null].filter(Boolean).join(' · ');
const mechanics={
 '1':'Strike one enemy with dual swords at zero or one Sonic Charge.',
 '3':'Deliver a powerful melee strike with a sword, greatsword or blunt weapon.',
 '4':'Gain a brief burst of movement speed.',
 '5':'Channel two Sonic Charges into a powerful double slash.',
 '6':'Send a focused blast of sonic force at a distant enemy.',
 '8':'Build Sonic Charges to power your attacks.',
 '11':'Break an enemy’s lock on you and interrupt their current attack.',
 '16':'Attempt a dagger blow; your angle affects the chance it lands.',
 '19':'Fire two arrows at the same enemy.',
 '21':'Recover from poison.',
 '28':'Taunt an enemy, drawing their attention to you.',
 '30':'Strike an enemy from behind with a dagger.',
 '36':'Sweep your polearm to damage nearby enemies.',
 '48':'Sweep your polearm to damage and stun nearby enemies.',
 '56':'Fire a powerful arrow at an enemy.',
 '61':'Remove bleeding.',
 '69':'Sacrifice your own health to heal an ally.',
 '70':'Deal dark magic damage and heal based on the health the target loses.',
 '78':'Temporarily increase physical attack.',
 '82':'Increase physical defense at the cost of physical attack.',
 '86':'Reflect a portion of incoming melee basic attack damage.',
 '92':'Bash an enemy with a shield to damage and stun them.',
 '96':'Inflict bleeding with a dagger.',
 '100':'Strike an enemy with a blunt weapon to damage and stun them.',
 '101':'Fire an arrow that damages and stuns an enemy.',
 '102':'Reduce an enemy’s movement speed.',
 '110':'Become stationary to gain defensive bonuses.',
 '112':'Reduce damage taken from bow attacks.',
 '113':'Increase basic attack range with a bow.',
 '121':'Temporarily increase maximum health and recover health.',
 '122':'Reduce an enemy’s physical defense.',
 '130':'Temporarily increase attack speed at the cost of movement speed.',
 '137':'Increase basic attack critical hit chance.',
 '153':'Improve shield blocking while carrying a shield.',
 '169':'Increase movement speed.',
 '171':'Recover health and mana while running.',
 '193':'Increase the damage of physical basic attack critical hits.',
 '208':'Increase physical attack with a bow.',
 '209':'Increase physical attack with a dagger.',
 '225':'Gain evasion while running.',
 '233':'Improve physical defense while wearing light armor.',
 '263':'Attempt a powerful dagger blow.',
 '283':'Summon your Dark Panther to fight alongside you.',
 '344':'Attempt a lethal dagger blow.',
 '345':'Release a sonic attack and generate charges.',
 '313':'Activate with a bow to gain physical attack, accuracy and critical hit chance for 15 seconds. You cannot move, but can attack and cast skills. Cooldown: 60 seconds. Does not increase attack range.',
 '413':'Temporarily increases bow physical attack and attack speed by 20%, while reducing attack range by 300.',
 '414':'Temporarily increases bow physical attack, accuracy and critical hit damage, while reducing attack speed by 20%.',
 '58':'Restore your own health.',
 '356':'Human dagger classes improve the success of Blow skills for 30 seconds, with a frontal penalty. Wind Rider instead changes basic attack critical hit chance: −30% from the front, +30% from the side and +60% from behind for 120 seconds.',
 '131':'When selected as a talent, increases accuracy by 6 / 8 / 10 and reduces physical defense by 10%.',
 '99':'Increases bow attack speed by 8% / 12%.',
 '303':'Increases maximum mana by 10% / 15% / 20% / 25%.',
 '415':'Reduces mana cost of physical skills by 10% / 20% / 30%.',
 '416':'Reduces physical skill cooldowns by 10% / 20% / 30%.',
};
function skillPage(id){
 const s=S[id];if(!s?.playable)return hero('Skill not available','Explore skills from the available classes.');
 const roles=skillRoles(id),type=skillType(roles);
 let html='<section class="skill-hero hero">'+icon(id)+'<div><div class="eyebrow">'+e(type)+'</div><h1>'+e(s.name)+'</h1>'+
 (mechanics[id]?'<p class="lead">'+e(mechanics[id])+'</p>':'')+'</div></section>';
 const approved=approvedEffect(id);
 if(approved)html+='<div class="skill-effect">'+e(approved)+'</div>';
 const stacking=stackingSummary(id);
 if(stacking)html+='<p class="skill-interaction">'+e(stacking)+'</p>';
 const ranks=D.sourceStats?.[id]??{},active=roles.actions.length>0;
 if(Object.keys(ranks).length){
  const values=Object.values(ranks);
  if(values.some(row=>row.levelOneTotalMana!=null))html+='<p class="skill-interaction">At level 1: '+e(values.find(row=>row.levelOneTotalMana!=null).levelOneTotalMana)+' total mana. From level 2 onward, use the ranked mana costs below.</p>';
  const fields=active?[['power','Power',1,''],['mp','Mana cost',1,''],['mpInitial','Initial mana',1,''],['hp','Health cost',1,''],['reuseMs','Cooldown',1000,'s'],['hitMs','Cast',1000,'s'],['durationSeconds','Duration',1,'s']]:[];
  const retained=fields.filter(([key])=>values.some(row=>row[key]!=null&&row[key]>0));
  const common=retained.filter(([key])=>values.every(row=>row[key]===values[0][key]));
  const varying=retained.filter(f=>!common.includes(f));
  const display=(row,[key,label,scale,unit])=>row[key]!=null?numberFormat(row[key]/scale)+unit:'—';
  const facts=common.map(f=>'<div><strong>'+e(display(values[0],f))+'</strong><span>'+e(f[1])+'</span></div>').join('');
  const effectRows=Object.keys(ranks).map(rank=>approvedEffect(id,rank)||sourceMetrics(id,rank,'passive')||'');
  const effects=effectRows.some(Boolean);
  html+='<h2>Skill ranks</h2><p class="rank-note">Values may change during playtesting.</p>'+
   (facts?'<div class="skill-facts">'+facts+'</div>':'')+
   '<div class="table-scroll"><table><thead><tr><th>Rank</th>'+varying.map(f=>'<th>'+e(f[1])+'</th>').join('')+(effects?'<th>Effects</th>':'')+'</tr></thead><tbody>'+
   Object.keys(ranks).map((rank,i)=>'<tr><td>'+e(rank)+'</td>'+varying.map(f=>'<td>'+e(display(ranks[rank],f))+'</td>').join('')+(effects?'<td>'+e(effectRows[i]||'—')+'</td>':'')+'</tr>').join('')+'</tbody></table></div>';
 }
 const actions=roles.actions.flatMap(c=>c.slots.filter(s=>String(s.id)===id||s.sequenceIds?.map(String).includes(id)).map(s=>{
  const condition=[s.key,s.weapons?.join(' / '),s.talent?'Talent required':null,s.sequenceIds?s.label:null].filter(Boolean).join(' · ');
  return '<a class="skill-class" href="#class/'+c.id+'"><strong>'+e(c.name)+'</strong><small>'+e(condition)+'</small></a>';
 }));
 const links=(title,items)=>items.length?'<h2>'+title+'</h2><div class="skill-classes">'+items.join('')+'</div>':'';
 const classItems=arr=>arr.map(c=>'<a class="skill-class" href="#class/'+c.id+'"><strong>'+e(c.name)+'</strong></a>');
 html+=links('Available on',actions)+links('Passive on',classItems(roles.natural))+links('Talent choices',roles.talents.map(c=>'<a class="skill-class" href="#class/'+c.id+'"><strong>'+e(c.name)+'</strong><small>Level '+e(c.tier)+(talentMeta(c,id)?' · '+e(friendlyText(talentMeta(c,id))):'')+'</small></a>'))+links('Automatic cubics',roles.cubics.map(c=>'<a class="skill-class" href="#class/'+c.id+'"><strong>'+e(c.name)+'</strong><small>Unlocks Lv '+e(c.cubicUnlockLevels?.[String(id)]??c.level)+'</small></a>'));
 return html;
}
function skills(){
 return hero('Skills','Explore abilities, passives and talents available to your hero.')+'<input id="skillSearch" class="search-wide" type="search" aria-label="Search skills" placeholder="Search skills"><div id="skillResults"></div>';
}
function renderSkillList(){
 const result=document.querySelector('#skillResults'), input=document.querySelector('#skillSearch');if(!result||!input)return;
 const q=input.value.trim().toLowerCase();
 const items=Object.entries(S).filter(([id,s])=>s.playable&&s.name.toLowerCase().includes(q)).sort((a,b)=>a[1].name.localeCompare(b[1].name));
 result.innerHTML='<p>'+items.length+' skills</p><div class="skill-catalog">'+items.map(([id,s])=>'<a class="skill-tile" href="#skill/'+encodeURIComponent(id)+'">'+icon(id)+'<div><strong>'+e(s.name)+'</strong><small>'+e(skillType(skillRoles(id)))+'</small></div></a>').join('')+'</div>';
}
// Keep equivalent branch positions level, without stretching the cards themselves.
function alignParallelStages(nodes){
 if(nodes.length<2)return;
 const tops=nodes.map(node=>node.querySelector(':scope > .timeline-stage').getBoundingClientRect().top);
 const target=Math.max(...tops);
 nodes.forEach((node,i)=>node.style.setProperty('--timeline-space',Math.max(0,target-tops[i])+'px'));
 // Each successive sibling represents an alternative evolution, not the same row
 // as the preceding sibling's descendant. Align corresponding paths recursively.
 const children=nodes.map(node=>Array.from(node.querySelector(':scope > .deeper-branches')?.children??[]));
 for(let i=0;i<Math.max(...children.map(kids=>kids.length));i++){
  alignParallelStages(children.map(kids=>kids[i]).filter(Boolean));
 }
}
function alignTimelineGroups(){
 for(const group of document.querySelectorAll('.first-branches')){
  // Derive offsets from the intrinsic layout on every pass (no cumulative gaps).
  for(const node of group.querySelectorAll('.branch-node'))node.style.removeProperty('--timeline-space');
  if(!group.closest('.atlas-family').open)continue;
  const rows=new Map();
  for(const node of group.children){
   if(node.hidden||!node.getClientRects().length)continue;
   // Responsive grids may wrap. Only columns on the same visual row compete.
   const row=Math.round(node.getBoundingClientRect().top);
   if(!rows.has(row))rows.set(row,[]);
   rows.get(row).push(node);
  }
  for(const nodes of rows.values())alignParallelStages(nodes);
 }
}
let timelineFrame=null,timelineObserver=null;
function scheduleTimelineAlignment(){
 if(timelineFrame!==null||typeof window.requestAnimationFrame!=='function')return;
 timelineFrame=window.requestAnimationFrame(()=>{timelineFrame=null;alignTimelineGroups()});
}
function observeTimelineStages(){
 timelineObserver?.disconnect();
 if(typeof ResizeObserver==='function'){
  timelineObserver=new ResizeObserver(scheduleTimelineAlignment);
  // Observe intrinsic card sizes, not the padding that this code writes.
  for(const stage of document.querySelectorAll('.first-branches .timeline-stage'))timelineObserver.observe(stage);
 }
 scheduleTimelineAlignment();
}
function applyBranchSelection(select){
 const family=Number(select.dataset.familyBranch), selected=select.value;
 branchSelections.set(family,selected);
 const group=select.closest('.atlas-family').querySelector('.first-branches');
 if(!group)return;
 group.classList.toggle('is-focused',Boolean(selected));
 for(const node of group.children)node.hidden=Boolean(selected)&&node.dataset.branchClass!==selected;
 scheduleTimelineAlignment();
}
function render(){
 const [section,id]=current();
 document.body.classList.toggle('atlas-view',section==='classes');
 for(const a of document.querySelectorAll('.top nav a')){const active=a.getAttribute('href')==='#'+(section==='class'?'classes':section==='skill'?'skills':section);if(active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}
 root.innerHTML=section==='class'&&C[id]?classPage(C[id],activeTab()):section==='skill'?skillPage(id):section==='skills'?skills():section==='buffs'?buffs():overview(activeTab());
 for(const select of document.querySelectorAll('[data-stage-weapon]'))select.addEventListener('change',()=>{
  const c=cls(select.dataset.stageWeapon), kit=select.closest('.stage-kit');
  kit.querySelector('.compact-keys').innerHTML=compactKeys(c,select.value);
  kit.querySelector('.stage-bar-detail').innerHTML=renderBar(c,select.value);
 });
 for(const family of document.querySelectorAll('[data-family-id]'))family.addEventListener('toggle',()=>{familyOpen.set(Number(family.dataset.familyId),family.open);scheduleTimelineAlignment()});
 for(const select of document.querySelectorAll('[data-family-branch]')){applyBranchSelection(select);select.addEventListener('change',()=>applyBranchSelection(select))}
 for(const button of document.querySelectorAll('[data-jump]'))button.addEventListener('click',()=>document.getElementById(button.dataset.jump)?.scrollIntoView({behavior:'smooth',block:'start'}));
 if(section==='skills'){renderSkillList();document.querySelector('#skillSearch').addEventListener('input',renderSkillList)}
 observeTimelineStages();
 observeNavigation();
 showTree();window.scrollTo(0,0);
}
let navigationOpen=true;
const navToggle=document.querySelector('#toggleClasses');
function setNavigation(open){
 navigationOpen=open;
 document.body.classList.toggle('navigation-hidden',!open);
 navToggle.setAttribute('aria-expanded',String(open));
 scheduleTimelineAlignment();
}
navToggle.addEventListener('click',()=>setNavigation(!navigationOpen));
search.addEventListener('input',showTree);
let navigationObserver=null;
function observeNavigation(){
 navigationObserver?.disconnect();
 if(typeof ResizeObserver!=='function')return;
 const header=document.querySelector('.top'), nav=document.querySelector('.progression-nav');
 const measure=()=>{
  document.body.style.setProperty('--top-height',header?.getBoundingClientRect().height+'px');
  document.body.style.setProperty('--progression-height',(nav?.getBoundingClientRect().height??0)+'px');
 };
 navigationObserver=new ResizeObserver(measure);
 if(header)navigationObserver.observe(header);
 if(nav)navigationObserver.observe(nav);
 measure();
}
window.addEventListener('resize',scheduleTimelineAlignment);
window.addEventListener('hashchange',render);render();

const STORM_FRAGMENT = "#version 300 es\nprecision highp float;\nuniform vec2 u_resolution;\nuniform float u_time;\nuniform float u_motion;\nout vec4 stormColor;\n            float Hash(vec2 samplePosition)\n            {\n                vec3 bits = fract(vec3(samplePosition.xyx) * .1031);\n                bits += dot(bits, bits.yzx + 33.33);\n                return fract((bits.x + bits.y) * bits.z);\n            }\n\n            float Noise(vec2 samplePosition)\n            {\n                vec2 cell = floor(samplePosition);\n                vec2 weight = fract(samplePosition);\n                weight *= weight * (3.0 - 2.0 * weight);\n                float lower = mix(Hash(cell), Hash(cell + vec2(1.0, 0.0)), weight.x);\n                float upper = mix(Hash(cell + vec2(0.0, 1.0)), Hash(cell + 1.0), weight.x);\n                return mix(lower, upper, weight.y);\n            }\n\n            float Clouds(vec2 samplePosition)\n            {\n                mat2 turn = mat2(1.71, -1.12, 1.12, 1.71);\n                float value = Noise(samplePosition) * .49;\n                samplePosition = turn * samplePosition + 19.7;\n                value += Noise(samplePosition) * .26;\n                samplePosition = turn * samplePosition + 13.2;\n                value += Noise(samplePosition) * .14;\n                samplePosition = turn * samplePosition + 7.8;\n                return value + Noise(samplePosition) * .08;\n            }\n\n            float Jagged(float height, float seed)\n            {\n                float cell = floor(height);\n                return mix(Hash(vec2(cell, seed)), Hash(vec2(cell + 1.0, seed)), fract(height)) - .5;\n            }\n\n            float BoltX(float height, float seed)\n            {\n                return .11 * height\n                    + .13 * Jagged(height * 4.0, seed)\n                    + .044 * Jagged(height * 13.0, seed + 41.0)\n                    + .012 * Jagged(height * 35.0, seed + 17.0);\n            }\n\n            // Each flash has its own channel through the cloud bank. The weaker return\n            // stroke can be seen through a larger cloud halo after the channels fade.\n            vec2 Lightning(vec2 uv, float seconds, float phase, float side)\n            {\n                float period = 13.3 + phase * .21;\n                float strike = floor((seconds + phase) / period);\n                float age = fract((seconds + phase) / period) * period;\n                if (age >= .68)\n                    return vec2(0.0);\n\n                float seed = strike + phase * 4.0;\n                float y = (uv.y - .34) / .52;\n                float location = side * (.58 + .13 * Hash(vec2(seed, 9.0)));\n                float x = (uv.x - location) * side;\n                float mainDistance = abs(x - BoltX(y, seed));\n                float mainMask = smoothstep(.07, .29, y) * (1.0 - smoothstep(.86, 1.03, y));\n\n                float forkProgress = (.64 - y) / .42;\n                float forkX = BoltX(.64, seed) + .20 * forkProgress\n                    + .05 * (Jagged(forkProgress * 7.0, seed + 8.0) - Jagged(0.0, seed + 8.0));\n                float forkDistance = abs(x - forkX);\n                float forkMask = smoothstep(0.0, .13, forkProgress) * (1.0 - smoothstep(.65, 1.0, forkProgress));\n\n                float branchProgress = (.78 - y) / .33;\n                float branchX = BoltX(.78, seed) - .18 * branchProgress\n                    + .041 * (Jagged(branchProgress * 8.0, seed + 25.0) - Jagged(0.0, seed + 25.0));\n                float branchDistance = abs(x - branchX);\n                float branchMask = smoothstep(0.0, .19, branchProgress) * (1.0 - smoothstep(.50, 1.0, branchProgress));\n\n                float pixelWidth = max(.0013, 1.10 / u_resolution.y);\n                float core = (1.0 - smoothstep(0.0, pixelWidth * 2.25, mainDistance)) * mainMask;\n                core += (1.0 - smoothstep(0.0, pixelWidth * 1.7, forkDistance)) * forkMask * .47;\n                core += (1.0 - smoothstep(0.0, pixelWidth * 1.3, branchDistance)) * branchMask * .33;\n                float halo = exp2(-mainDistance * 50.0) * mainMask * .19;\n                halo += exp2(-forkDistance * 45.0) * forkMask * .10;\n                halo += exp2(-dot(vec2(x, uv.y - .69), vec2(x, uv.y - .69)) * 13.0) * .27;\n\n                float returnStroke = exp2(-abs(age - .13) * 43.0) * .29;\n                float flash = exp2(-age * 35.0) * .74 + returnStroke;\n                return vec2(clamp(core, 0.0, 1.0) * flash, halo * max(flash, exp2(-age * 13.0) * .27));\n            }\n\n            float Dust(vec2 uv, float seconds, float scale, float seed)\n            {\n                vec2 samplePosition = uv * scale + vec2(-.09, -.14) * seconds;\n                vec2 cell = floor(samplePosition);\n                vec2 fraction = fract(samplePosition);\n                float random = Hash(cell + seed);\n                vec2 center = .2 + .6 * vec2(random, Hash(cell.yx + seed));\n                center += .1 * sin(center.yx * 17.0 + seconds * .43);\n                float distanceToCenter = length(fraction - center);\n                float twinkle = .42 + .58 * sin(random * 16.0 + seconds * .9);\n                float core = 1.0 - smoothstep(.008, .028, distanceToCenter);\n                float halo = 1.0 - smoothstep(0.0, .086, distanceToCenter);\n                return (core + .24 * halo) * max(twinkle, 0.0) * smoothstep(.67, .97, random);\n            }\n\n            void main()\n            {\n                float time = u_time;\n                vec2 uv = gl_FragCoord.xy / u_resolution;\n                float aspect = u_resolution.x / max(1.0, u_resolution.y);\n                vec2 view = vec2((uv.x - .5) * aspect, uv.y);\n                vec2 distanceFromLight = (view - vec2(.01, .51)) * vec2(1.02, 1.65);\n                float light = exp2(-dot(distanceFromLight, distanceFromLight) * 2.65);\n                vec2 position = view * vec2(3.6, 5.9) + vec2(.03, -.004) * time;\n                float warp = Noise(position * .57 + vec2(-.014, .018) * time);\n                float mass = Clouds(position + vec2(warp * 1.7, warp * 1.24));\n                float lowerCloud = Clouds(view * vec2(5.8, 10.0) - vec2(.044, -.008) * time + 31.6);\n                float billow = smoothstep(.2, .75, mass);\n                float smoke = smoothstep(.23, .76, lowerCloud);\n                float openSky = smoothstep(.13, .68, uv.y);\n                vec3 color = mix(vec3(.045, .088, .147), vec3(.043, .073, .126), openSky);\n                color += vec3(.12, .182, .244) * light;\n                color += vec3(.047, .080, .112) * billow;\n                color += vec3(.154, .202, .240) * light * billow;\n                color -= vec3(.038, .050, .060) * smoke * (.37 + .42 * light);\n\n                // Two distant ridgelines emerge through the shallower, horizontal fog.\n                float distantRidge = .18 + .107 * Noise(vec2(view.x * 4.6 + 3.0, 8.2))\n                    + .020 * Noise(vec2(view.x * 13.2, 4.4));\n                float nearRidge = .105 + .09 * Noise(vec2(view.x * 6.1 + .8, 19.0))\n                    + .023 * Noise(vec2(view.x * 17.6, 8.0));\n                float distanceMask = 1.0 - smoothstep(-.03, .038, uv.y - distantRidge);\n                float nearMask = 1.0 - smoothstep(-.033, .025, uv.y - nearRidge);\n                color = mix(color, vec3(.069, .108, .160) + .08 * light, distanceMask * .49);\n                color = mix(color, vec3(.041, .068, .114) + .06 * light, nearMask * .70);\n                float groundFog = exp2(-abs(uv.y - (.16 + .055 * smoke)) * 12.0);\n                float upperFog = exp2(-abs(uv.y - (.34 + .040 * billow)) * 18.0);\n                color += vec3(.101, .150, .191) * (groundFog * smoke * .72 + upperFog * light * .26);\n                vec2 groundFalloff = vec2(view.x * 2.1, (uv.y - .025) * 8.0);\n                float floorLight = exp2(-dot(groundFalloff, groundFalloff));\n                color += vec3(.075, .103, .132) * floorLight;\n\n                vec2 flashes = u_motion * .35 * (Lightning(view, time, 2.9, -1.0) + Lightning(view, time, 8.1, 1.0));\n                color += vec3(.52, .69, .87) * flashes.x * (.46 + .38 * billow);\n                color += vec3(.20, .36, .57) * flashes.y * (.56 + .44 * billow);\n\n                float particles = Dust(view, time, 8.1, 37.0) * .49 + Dust(view, time * .68, 15.9, 81.0) * .31;\n                color += vec3(.39, .64, .76) * particles * (.50 + .50 * light);\n                float vignette = smoothstep(.16, .69, length((uv - .5) * vec2(1.05, .8)));\n                color *= 1.0 - .33 * vignette;\n                color += (Hash(floor(gl_FragCoord.xy)) - .5) * .004;\n                color = clamp(color, 0.0, 1.0);\n\n    stormColor = vec4(color, 1.0);\n}\n";
// The GLSL fragment is generated from the Character Select Storm.shader.
(() => {
  const canvas = document.getElementById('stormBackground');
  if (!canvas || typeof canvas.getContext !== 'function') return;
  const gl = canvas.getContext('webgl2', {alpha:false, antialias:false, powerPreference:'low-power'});
  if (!gl) return; // CSS atmosphere remains visible.
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let frame = 0, last = -Infinity, time = 0, lost = false;
  const compile = (type, source) => {
    const shader = gl.createShader(type);
    gl.shaderSource(shader,source); gl.compileShader(shader);
    if (!gl.getShaderParameter(shader,gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader));
    return shader;
  };
  const program = gl.createProgram();
  try {
    gl.attachShader(program,compile(gl.VERTEX_SHADER,'#version 300 es\nvoid main(){vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));gl_Position=vec4(p*2.0-1.0,0.0,1.0);}'));
    gl.attachShader(program,compile(gl.FRAGMENT_SHADER,STORM_FRAGMENT));
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program,gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program));
  } catch (error) { console.warn('Storm background unavailable:', error); return; }
  gl.useProgram(program);
  const resolution=gl.getUniformLocation(program,'u_resolution');
  const seconds=gl.getUniformLocation(program,'u_time');
  const animated=gl.getUniformLocation(program,'u_motion');
  function draw(now) {
    frame=0;
    if (document.hidden || lost) return;
    if (now-last >= 41 || motion.matches) {
      if (!motion.matches && Number.isFinite(last)) time += Math.min(now-last,100)/1000;
      last=now;
      // Bound fill rate (especially on retina and mobile screens).
      const scale=Math.min(.65,960/Math.max(1,canvas.clientWidth),600/Math.max(1,canvas.clientHeight));
      const width=Math.max(1,Math.round(canvas.clientWidth*scale));
      const height=Math.max(1,Math.round(canvas.clientHeight*scale));
      if (canvas.width!==width || canvas.height!==height) {
        canvas.width=width; canvas.height=height; gl.viewport(0,0,width,height);
      }
      gl.uniform2f(resolution,width,height);
      gl.uniform1f(seconds,motion.matches?1:time);
      gl.uniform1f(animated,motion.matches?0:1);
      gl.drawArrays(gl.TRIANGLES,0,3);
      canvas.dataset.stormState=motion.matches?'static':'animated';
    }
    if (!motion.matches) frame=requestAnimationFrame(draw);
  }
  function restart() {
    if (frame) cancelAnimationFrame(frame);
    frame=0; last=-Infinity;
    if (!document.hidden && !lost) frame=requestAnimationFrame(draw);
  }
  document.addEventListener('visibilitychange',restart);
  window.addEventListener('resize',restart,{passive:true});
  motion.addEventListener('change',restart);
  canvas.addEventListener('webglcontextlost',event=>{
    event.preventDefault(); lost=true; restart(); canvas.dataset.stormState='fallback';
  });
  // A restore can use the CSS fallback until reload, rather than reuse invalid GL objects.
  restart();
})();
