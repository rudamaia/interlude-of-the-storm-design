'use strict';
const D=window.DESIGN, C=D.classes, S=D.skills, P=D.policy;
const root=document.querySelector('main'), tree=document.querySelector('#tree'), search=document.querySelector('#search');
const REPO='https://github.com/rudamaia/interlude-of-the-storm-design';
const races={HUMAN:'Human',ELF:'Elf',DARK_ELF:'Dark Elf',ORC:'Orc',DWARF:'Dwarf'};
const e=v=>String(v??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
const cls=k=>C[String(k)];
const name=k=>S[String(k)]?.name??'Skill #'+k;
const icon=(id,kind='skills')=>D.icons?.[kind]?.includes(String(id))?'<img class="game-icon" src="icons/'+kind+'/'+encodeURIComponent(id)+'.png" alt="" loading="lazy" width="48" height="48">':'';
const skillLink=(id,extra='')=>'<a '+(extra?'class="'+extra+'" ':'')+'href="#skill/'+encodeURIComponent(id)+'">'+e(name(id))+'</a>';
const classLink=c=>'<a href="#class/'+c.id+'">'+e(c.name)+'</a>';
const status=c=>'<span class="tag '+(c.reviewed?'ok':'warn')+'">'+(c.reviewed?'Design revisado':'Fonte · não revisado')+'</span>';
const sorted=Object.values(C).sort((a,b)=>a.name.localeCompare(b.name));
const children=id=>sorted.filter(c=>c.parent===id);
const current=()=>decodeURIComponent(location.hash.slice(1)||'classes').split('/');
let showSourceRanks=true;
const branchSelections=new Map();
let filter='all';
const issue=(subject,body)=>REPO+'/issues/new?title='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body+'\n\nDecisão de referência: #'+D.decision);
function suggestion(subject,body){return '<a class="button" href="'+e(issue(subject,body))+'">Sugerir mudança ↗</a>'}
function showTree(){
 const q=search.value.trim().toLowerCase(), [section,sel]=current();
 let h='';
 function render(c,depth){
  if((filter==='all'||c.reviewed)&&(!q||c.name.toLowerCase().includes(q)))h+='<a class="tree-link '+(c.reviewed?'review':'')+'" style="padding-left:'+Math.min(8+depth*13,58)+'px" '+(section==='class'&&String(c.id)===sel?'aria-current="page"':'')+' href="#class/'+c.id+'"><span class="dot"></span>'+e(c.name)+'</a>';
  for(const k of children(c.id))render(k,depth+1);
 }
 for(const [id,label] of Object.entries(races)){
  const before=h.length;h+='<div class="race">'+label+'</div>';const after=h.length;
  for(const c of sorted.filter(c=>c.race===id&&c.parent===null))render(c,0);
  if(after===h.length)h=h.slice(0,before);
 }
 if(q){const ss=Object.entries(S).filter(([id,s])=>(s.name+' '+id).toLowerCase().includes(q)).slice(0,20);if(ss.length)h+='<div class="race">Habilidades</div>'+ss.map(([id,s])=>'<a class="tree-link" href="#skill/'+encodeURIComponent(id)+'">'+e(s.name)+'</a>').join('')}
 tree.innerHTML=h||'<p>Nenhum resultado.</p>';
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
const numberFormat=n=>Number(n).toLocaleString('pt-BR',{maximumFractionDigits:3});
function approvedEffect(id,rank){
 const v=D.passiveConversions.approvedMagnitudes[String(id)];
 const f=P.fallbacks[String(id)];
 const range=values=>rank&&values[rank-1]!=null?numberFormat(values[rank-1]):values.map(numberFormat).join(' / ');
 if(v){
  if(v.accuracy!=null)return '+'+v.accuracy+' Accuracy · 0 MP';
  if(v.criticalDamageFlat)return '+'+range(v.criticalDamageFlat)+' dano crítico básico · 0 MP';
  if(v.darkResistancePercent)return '+'+range(v.darkResistancePercent)+'% Resistência Dark · 0 MP';
  if(v.flatPDefRanks)return '+'+range(v.flatPDefRanks)+' P.Def · ×'+numberFormat(v.shieldBlockChanceMultiplier)+' chance de bloqueio';
  if(v.additionalShieldDefenseEndpoints)return '+'+v.additionalShieldDefenseEndpoints.map(numberFormat).join('–')+' defesa de escudo adicional · evolui Guard Stance';
 }
 if(f&&f.designScope==='approved_reviewed'){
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
  const parts=[value('power')!==null?'Potência '+value('power'):null,value('mp')!==null?'MP '+value('mp'):null,all.some(r=>r.mpInitial>0)?'MP inicial '+value('mpInitial'):null,all.some(r=>r.hp>0)?'HP '+value('hp'):null,value('reuseMs',1000)!==null?'CD '+value('reuseMs',1000)+'s':null];
  return parts.filter(Boolean).join(' · ');
 }
 const ops=(selected?.effects??all[0]?.effects??[]).slice(0,2).map(o=>{
  const symbol=o.operation==='mul'?'×':o.operation==='sub'?'−':o.operation==='add'?'+':'';
  return symbol+numberFormat(o.value)+' '+o.stat+(o.condition_xml?' (cond.)':'');
 });
 return ops.join(' · ')+(ops.length&&!rank?' (primeiro rank documentado)':'');
}
function cardMetrics(id,kind,rank){
 if(!id)return '';
 const approved=approvedEffect(id,rank);
 if(approved)return '<small class="metric approved"><b>Design aprovado</b> '+e(approved)+'</small>';
 const ref=sourceMetrics(id,rank,kind);
 return ref?'<small class="metric reference"><b>Fonte</b> '+e(ref)+'</small>':'';
}
function timelineCard(kind,title,meta,id,level,rank){
 const compact=kind==='passive';
 const label=id?'<a href="#skill/'+encodeURIComponent(id)+'">'+e(title)+'</a>':e(title);
 const metric=id?cardMetrics(id,kind,rank):'';
 return '<article class="timeline-card '+kind+'" aria-label="'+e(title+(level?' · Lv '+level:'')+(meta?' · '+meta:''))+'">'+
 (id?icon(id):'')+'<div class="timeline-copy">'+(!compact?'<div class="event-meta"><span class="event-type">'+({active:'Ativa',talent:'Talento',gate:'Marco'}[kind])+'</span></div>':'')+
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
 return '<section class="timeline-equipment"><h4>Equipamento '+grade+'</h4><div class="gear-list">'+gearCards(c,grade)+'</div></section>';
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
 return '<section class="tattoo-milestone"><h4> Tattoos · '+config.slots+' '+(config.slots===1?'slot':'slots')+' · até +'+config.maxPotency+'/−'+config.maxPotency+'</h4><div class="dye-grid">'+[...pairs.values()].map(items=>{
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
  const icons=choices.filter(([s])=>s.id&&!seen.has(s.id)&&seen.add(s.id)).map(([s])=>icon(s.id)).join('');
  const kind=hold.length&&tap.length?'Tap / Hold':hold.length?'Hold':tap.length>1&&tap.every(s=>s.weapons?.length)?'Por arma':tap.length>1?'Por cargas':'';
  const caption=kind||(choices[0][0].label??name(choices[0][0].id));
  return '<div class="mini-key" title="'+e(label)+'"><kbd>'+e(g.key)+'</kbd><div class="mini-icons">'+(icons||'<span>—</span>')+'</div><small>'+e(caption)+'</small></div>';
 }
 const main=c.bar.slice(0,5).map(item).join(''),aux=c.bar.slice(5).map(item).join('');
 return (main?'<div class="mini-bar">'+main+'</div>':'')+(aux?'<div class="mini-bar mini-aux">'+aux+'</div>':'');
}
function compactBar(c){
 const selector=c.weapons.length>1?'<label class="stage-weapon-label">Arma <select data-stage-weapon="'+c.id+'"><option value="">Todas</option>'+c.weapons.map(w=>'<option value="'+e(w)+'">'+e(w)+'</option>').join('')+'</select></label>':'';
 return '<div class="stage-kit"><div class="stage-kit-head"><strong>Barra de habilidades</strong>'+selector+'</div><div class="compact-keys">'+compactKeys(c)+'</div><details class="stage-bar-full"><summary>Teclas e condições</summary><div class="stage-bar-detail">'+renderBar(c)+'</div></details></div>';
}
function talentName(c,id){
 const profiles=c.talentArmorVariants?.[id];
 return profiles?.length===1?profiles[0]+' Armor Mastery':name(id);
}
function talentMeta(c,id){
 const profiles=c.talentArmorVariants?.[id];
 return profiles?'+100% da contribuição natural de P.Def · '+profiles.join(' / '):null;
}
function timelineStage(c){
 if(!c.reviewed)return '';
 const {added,newPassives}=stageChanges(c);
 const slotMeta=s=>[s.key.startsWith('Hold ')?s.key.replace('Hold ','Segurar '):'Tecla '+s.key,s.weapons?.join(' / '),s.maxCharges!=null?(s.minCharges??0)+'–'+s.maxCharges+' cargas':s.minCharges!=null?s.minCharges+'+ cargas':null,s.talent?'Se selecionado no Lv '+c.tier:null].filter(Boolean).join(' · ');
 const events=new Map();
 const event=lv=>{if(!events.has(lv))events.set(lv,{active:[],passive:[],gate:[],ranks:[],talents:[]});return events.get(lv)};
 const start=event(c.level);

 for(const s of added.filter(s=>!s.talent)){
  start.active.push(timelineCard('active',s.label??name(s.id),slotMeta(s)+(s.id&&sourceRankLevel(c,s.id)!=null?' · Fonte Lv '+sourceRankLevel(c,s.id):''),s.id,c.level));
 }
 for(const id of newPassives){
  start.passive.push(timelineCard('passive',name(id),(P.fallbacks[id]?'Fallback · 0 MP · sem tecla':'Natural · sem tecla')+(sourceRankLevel(c,id)!=null?' · Fonte Lv '+sourceRankLevel(c,id):''),id,c.level));
 }
 for(const row of rankEvents(c)){
  event(row.lv).ranks.push({...row,html:timelineCard(row.kind,name(row.id)+' · rank '+row.rank,'C2 ref. · Fonte Lv '+row.source,row.id,row.lv,row.rank)});
 }
 const tier=event(c.tier);
 for(const id of c.talents){const action=c.slots.find(s=>String(s.talent)===id);tier.talents.push(timelineCard('talent',talentName(c,id),action?slotMeta(action):talentMeta(c,id)||'Permanece na build se escolhido',id,c.tier));}
 if(c.level===30){event(35);event(40);}
 const rows=[...events].sort((a,b)=>a[0]-b[0]).map(([lv,g])=>{
  const lanes=(act,pas)=>'<div class="timeline-lanes"><div class="timeline-lane active-lane">'+act.join('')+'</div><div class="timeline-lane passive-lane">'+pas.join('')+'</div></div>';
  const onlyRanks=!g.gate.length&&!g.active.length&&!g.passive.length&&!g.talents.length&&!gradeFor[lv];
  return '<div class="timeline-row'+(onlyRanks?' reference-only-row':'')+'" data-level="'+lv+'"><div class="level-heading"><span>Lv '+lv+'</span></div>'+
   (g.gate.length?'<div class="timeline-event gate-event">'+g.gate.join('')+'</div>':'')+
   (g.active.length||g.passive.length?lanes(g.active,g.passive):'')+
   (g.talents.length?'<div class="talent-choice"><strong>Escolha 1 de '+g.talents.length+'</strong><div class="timeline-talent-options">'+g.talents.join('')+'</div></div>':'')+
   (g.ranks.length?'<div class="reference-ranks"><div class="rank-caption">Ranks da fonte (projeção)</div>'+lanes(g.ranks.filter(r=>r.kind==='active').map(r=>r.html),g.ranks.filter(r=>r.kind==='passive').map(r=>r.html))+'</div>':'')+
   (gradeFor[lv]?equipmentAt(c,gradeFor[lv]):'')+tattooCards(c,lv)+'</div>';
 }).join('');
 return '<section class="timeline-stage"><header class="stage-head"><div><h3>'+classLink(c)+'</h3><small>Lv '+c.level+'–'+endLevel(c)+' · '+e(c.weapons.join(' / '))+'</small></div><span class="stage-grade">'+gradeFor[c.level]+'</span></header>'+
 compactBar(c)+'<div class="timeline-body"><div class="timeline-column-labels"><span>Ativas</span><span>Passivas</span></div>'+rows+
 '</div></section>';
}
function branchTree(c){
 const kids=children(c.id).filter(a=>a.reviewed);
 return '<div class="branch-node" data-branch-class="'+c.id+'">'+timelineStage(c)+(kids.length?'<div class="branch-children '+(c.level===1?'first-branches':'deeper-branches')+'">'+kids.map(branchTree).join('')+'</div>':'')+'</div>';
}
function rankControl(){return '<div class="atlas-controls"><label><input type="checkbox" id="rankVisibility" '+(showSourceRanks?'checked':'')+'> Exibir ranks da fonte</label><span>Desmarque para comparar apenas kits, talentos e marcos.</span></div>'}
function overview(){
 let html='<section class="atlas-heading"><div><h1>Progressão de classes</h1><p>Habilidades, talentos e evoluções da partida</p></div><div class="timeline-legend"><span class="legend-dot active">Ativa</span><span class="legend-dot passive">Passiva</span><span class="legend-dot talent">Talento</span><span class="legend-dot gate">Evolução</span></div></section>';
 html+=rankControl()+'<p class="timeline-note">O kit aparece na evolução da classe; suas habilidades podem depender de aquisição, arma ou talento. Ranks marcados C2 ref. são a projeção da aquisição original, não concessões confirmadas. Clique na habilidade para consultar sua definição.</p>';
 const roots=sorted.filter(c=>c.reviewed&&c.parent===null).sort((a,b)=>a.id-b.id);
 for(const [i,c] of roots.entries()){
  const options=children(c.id).filter(x=>x.reviewed);
  const selected=branchSelections.get(c.id)??'';
  html+='<details class="atlas-family" '+(i===0?'open':'')+'><summary><strong>'+e(c.name)+'</strong><span>'+e(races[c.race])+' · cadeia de evoluções</span></summary><div class="atlas-family-controls"><label>Comparar evoluções <select data-family-branch="'+c.id+'"><option value="">Todas</option>'+options.map(x=>'<option value="'+x.id+'" '+(String(x.id)===selected?'selected':'')+'>'+e(x.name)+'</option>').join('')+'</select></label></div><div class="atlas-body">'+branchTree(c)+'</div></details>';
 }
 html+='<h2>Demais linhagens</h2><p>Catálogo fonte, sem design de partida aprovado.</p><div class="race-grid">';
 for(const [id,label] of Object.entries(races)){
 const leaves=sorted.filter(c=>c.race===id&&!c.reviewed&&!children(c.id).length);
 if(leaves.length)html+='<section class="race-card"><h3>'+label+'</h3>'+leaves.map(c=>'<div class="route">'+c.ancestry.map((k,i)=>{const a=cls(k);return (i?'<span class="arrow">›</span>':'')+classLink(a)}).join('')+'</div>').join('')+'</section>';
 }
 return html+'</div>';
}
function pills(ids){return '<div class="pills">'+ids.map(id=>skillLink(id,'pill'+(P.fallbacks[id]?' fallback':''))).join('')+'</div>'}
function rankTable(rows){
 const grouped={};
 for(const [id,rank,level] of rows){const k=id+'|'+level;(grouped[k]??={id,level,ranks:[]}).ranks.push(rank)}
 const values=Object.values(grouped).sort((a,b)=>a.level-b.level||name(a.id).localeCompare(name(b.id)));
 if(!values.length)return '<p>Sem aquisições diretas registradas.</p>';
 return '<div class="table-scroll"><table><thead><tr><th>Nível fonte</th><th>Habilidade</th><th>Ranks</th></tr></thead><tbody>'+values.map(r=>'<tr><td>'+r.level+'</td><td>'+skillLink(r.id)+'</td><td>'+r.ranks.join(', ')+'</td></tr>').join('')+'</tbody></table></div>';
}
function renderBar(c,weapon=''){
 function mode(group,kind){
  const variants=group[kind].filter(s=>!weapon||!s.weapons?.length||s.weapons.includes(weapon));
  if(!variants.length)return '';
  return '<div class="bar-mode"><span class="mode-label">'+(kind==='tap'?'Pressionar':'Segurar')+'</span>'+variants.map(s=>{
   const charges=s.minCharges!=null||s.maxCharges!=null?(s.maxCharges==null?s.minCharges+'+ cargas':s.minCharges===s.maxCharges?s.minCharges+' cargas':(s.minCharges??0)+'–'+s.maxCharges+' cargas'):null;
   const detail=[s.weapons?.length?'Arma: '+s.weapons.join(' / '):null,charges,s.talent?'Requer talento selecionado':null,s.decision?'Decisão #'+s.decision:'Base legada'].filter(Boolean).join(' · ');
   return '<div class="bar-variant">'+icon(s.id)+(s.id?(s.label&&s.label!==name(s.id)?'<a href="#skill/'+encodeURIComponent(s.id)+'">'+e(s.label)+'</a>':skillLink(s.id)):'<strong>'+e(s.label)+'</strong>')+'<small>'+e(detail)+'</small></div>';
  }).join('')+'</div>';
 }
 function group(g){
  const modes=mode(g,'tap')+mode(g,'hold');
  return modes?'<section class="slot"><header><span class="key">'+e(g.key)+'</span></header>'+modes+'</section>':'';
 }
 const main=c.bar.slice(0,5).map(group).join(''),aux=c.bar.slice(5).map(group).join('');
 return (main?'<div class="slot-grid main-bar">'+main+'</div>':'')+(aux?'<h3 class="bar-heading">Atalhos auxiliares</h3><div class="slot-grid aux-bar">'+aux+'</div>':'');

}
function classPage(c){
 const path=c.ancestry.map(k=>classLink(cls(k))).join(' <span>›</span> ');
 let html='<div class="crumb">'+path+'</div>'+hero(c.name,(races[c.race]||c.race)+' · '+(c.reviewed?'Progressão de design e reconciliações aprovadas.':'Árvore fonte; as decisões de MOBA desta classe ainda não foram revisadas.'),'<div class="actions">'+suggestion('Design: '+c.name,'Classe #'+c.id+' — '+c.name+'\nMudança sugerida:\nRacional:')+'</div>','Classe '+c.id)+status(c);
 const next=children(c.id);
 if(c.reviewed){
  html+='<nav class="class-sections" aria-label="Seções da classe">'+[['class-kit','Barra de habilidades'],['class-talents','Talentos'],['class-gear','Equipamento'],['class-tattoos','Tattoos'],['class-passives','Passivas'],['class-timeline','Timeline']].map(([id,label])=>'<button type="button" data-jump="'+id+'">'+label+'</button>').join('')+'</nav>';
  html+='<section id="class-kit" class="class-section"><h2>Barra de habilidades</h2><p>Uma posição por tecla. Variantes dependem da arma, cargas ou tempo de pressão. Tap e Hold têm cooldowns independentes.</p>';
  if(c.weapons.length>1)html+='<label class="weapon-filter">Arma equipada <select id="barWeapon"><option value="">Todas as variantes</option>'+c.weapons.map(w=>'<option value="'+e(w)+'">'+e(w)+'</option>').join('')+'</select></label>';
  html+='<div id="classBar">'+renderBar(c)+'</div></section>';
  html+='<section id="class-talents" class="class-section"><h2>Talentos da build</h2><div class="talent-route">';
  for(const k of c.ancestry){const a=cls(k);if(a.level===1)continue;html+='<div class="talent-tier"><span>Lv '+a.tier+' · '+e(a.name)+'</span><small>Escolher uma opção</small><div class="talent-options">'+a.talents.map(id=>'<div class="talent-option">'+icon(id)+'<a href="#skill/'+encodeURIComponent(id)+'">'+e(talentName(a,id))+'</a>'+(talentMeta(a,id)?'<small>'+e(talentMeta(a,id))+'</small>':cardMetrics(id,'talent'))+'</div>').join('')+'</div></div>'}
  html+='</div></section>';
  html+='<section id="class-gear" class="class-section"><h2>Equipamento</h2><div class="pills">'+[...c.weapons,...c.armor,'Shield: '+c.shield].map(v=>'<span class="pill">'+e(v)+'</span>').join('')+'</div><div class="gear-grades">'+Object.entries(gradeFor).filter(([lv])=>Number(lv)<=endLevel(c)).map(([lv,grade])=>'<details class="stage-gear" '+(Number(lv)===c.level?'open':'')+'><summary>Lv '+lv+' · '+grade+'</summary><div class="gear-list">'+gearCards(c.ancestry.map(cls).filter(a=>a.level<=Number(lv)).at(-1)||c,grade)+'</div></details>').join('')+'</div></section>';
  html+='<section id="class-tattoos" class="class-section"><h2>Tattoos</h2>'+c.ancestry.map(k=>{const a=cls(k);return '<div class="tattoo-stage-label">Lv '+(a.level===1?5:a.level)+'</div>'+tattooCards(a,a.level===1?5:a.level)}).join('')+'</section>';
  html+='<section id="class-passives" class="class-section"><h2>Passivas naturais</h2><p>Registro de passivas da classe, com os fallbacks naturais reconciliados. Não confundir aquisição fonte com concessão automática.</p>'+pills([...new Set(c.natural)].filter(id=>!P.fallbacks[id]));
  if(c.fallbacks.length){
   const natural=c.fallbacks.filter(id=>P.fallbacks[id]?.gate==='natural'), selected=c.fallbacks.filter(id=>P.fallbacks[id]?.gate!=='natural');
   html+='<h3>Fallbacks compartilhados</h3><p>Zero MP e nenhum botão; suprimidos por buffs ativos equivalentes. Equipamento e rank continuam condicionando o efeito.</p>'+
   (natural.length?'<h4>Naturais</h4>'+pills(natural):'')+(selected.length?'<h4>Dependem da seleção de talento</h4>'+pills(selected):'')+'<p><a href="#buffs">Ver as famílias de supressão →</a></p>';
  }
  html+='</section>';
  if(next.length)html+='<h2>Próximas classes</h2><div class="pills">'+next.map(a=>'<a class="pill" href="#class/'+a.id+'">'+e(a.name)+'</a>').join('')+'</div>';
  html+='<section id="class-timeline" class="class-section"><h2>Timeline da build</h2>'+rankControl()+'<div class="timeline-route">'+c.ancestry.map(k=>timelineStage(cls(k))).join('')+'</div></section>';
 }else{html+='<div class="note">Nenhum talento, slot, nível de match ou concessão criada automaticamente. Abaixo estão apenas os dados de aquisição da fonte.</div>'}
 html+='<h2>Aquisição original por etapa</h2><p>Níveis da fonte, não níveis de partida do MOBA. Abra os ancestrais para examinar sua contribuição.</p>';
 for(const k of c.ancestry){const a=cls(k);html+='<details class="family" '+(a.id===c.id?'open':'')+'><summary>'+e(a.name)+' · '+a.sourceRows.length+' registros</summary>'+rankTable(a.sourceRows)+'</details>'}
 return html;
}
const scopes={approved_reviewed:'Convertida · design revisado',already_passive_suppression_only:'Passiva existente · supressão',source_policy_only:'Política fonte · sem concessão'};
function magnitude(f){
 const m=f.magnitude;
 if(m.canonicalRef){
  const v=D.passiveConversions.approvedMagnitudes[String(f.sourceId)];
  if(v?.accuracy)return '+'+v.accuracy+' Accuracy';
  if(v?.criticalDamageFlat)return '+'+v.criticalDamageFlat.join(' / ')+' dano crítico básico (flat)';
  if(v?.darkResistancePercent)return v.darkResistancePercent.join(' / ')+'% resistência Dark';
 }
 return m.ranks?m.ranks.join(' / ')+' · '+m.unit:m.rankMultiplier?'×'+m.rankMultiplier+' dos ranks originais · '+m.unit:m.stunRanks?'Stun '+m.stunRanks.join(' / ')+'%; Sleep '+m.sleepRanks.join(' / ')+'%':JSON.stringify(m);
}
function buffs(){
 let html=hero('Buffs compartilhados','Um efeito passivo de fallback não se acumula com o buff ativo equivalente.','<a class="button" href="'+REPO+'/blob/main/docs/design/self-buff-families.md">Especificação ↗</a>','#292 · Regra global');
 html+='<div class="stats"><div class="stat"><strong>5</strong><span>Novas conversões revisadas</span></div><div class="stat"><strong>3</strong><span>Passivas com supressão</span></div><div class="stat"><strong>12</strong><span>Classificadas para revisão futura</span></div></div><h2>Como funciona</h2><div class="progress"><div class="step"><span class="tag ok">01</span><strong>Sem buff ativo</strong><small>Melhor fallback elegível aplicado.</small></div><div class="step"><span class="tag blue">02</span><strong>Buff equivalente recebido</strong><small>Suprime componente da mesma família.</small></div><div class="step"><span class="tag ok">03</span><strong>Último buff removido</strong><small>Fallback volta automaticamente.</small></div></div><h2>Conversões e grupos de efeito</h2><div class="table-scroll"><table><thead><tr><th>Self buff</th><th>Magnitude</th><th>Família / providers</th><th>Escopo</th></tr></thead><tbody>';
 for(const [id,f] of Object.entries(P.fallbacks).sort((a,b)=>Object.keys(scopes).indexOf(a[1].designScope)-Object.keys(scopes).indexOf(b[1].designScope))){
 const fs=(Array.isArray(f.family)?f.family:(f.families||[f.family])).filter(Boolean);
 html+='<tr><td>'+skillLink(id)+'<br><small>'+e(f.gate)+'</small></td><td>'+e(magnitude(f))+'</td><td>'+fs.map(k=>e(P.families[k]?.label??k)+'<br><small>'+ (P.families[k]?.providers??[]).map(p=>skillLink(p.sourceId)).join(' · ')+'</small>').join('<br>')+'</td><td><span class="tag '+(f.designScope==='source_policy_only'?'warn':'ok')+'">'+e(scopes[f.designScope])+'</span></td></tr>';
 }
 html+='</tbody></table></div><h2>Auditoria completa</h2><p>'+P.counts.selfAndTargetableCandidates+' candidatos da fonte, sem novas concessões automáticas.</p><div class="table-scroll"><table><thead><tr><th>Skill</th><th>Disposição</th><th>Racional</th></tr></thead><tbody>'+P.sourceInventory.map(v=>'<tr><td>'+skillLink(v.sourceId)+'</td><td>'+e(({fallback:'Fallback',retain_unique:'Preservar identidade',excluded:'Excluída',targetable_not_self_only:'Alvo externo'})[v.disposition]||v.disposition)+'</td><td>'+e(v.reason)+'</td></tr>').join('')+'</tbody></table></div>';
 return html;
}
function skillPage(id){
 const s=S[id];if(!s)return hero('Skill não encontrada','Volte ao catálogo.');
 const f=P.fallbacks[id], inv=P.sourceInventory.find(v=>String(v.sourceId)===id);
 const directly=sorted.filter(c=>c.sourceRows.some(r=>String(r[0])===id));
 const talents=sorted.filter(c=>c.reviewed&&c.talents.includes(id));
 const actions=sorted.filter(c=>c.reviewed&&c.slots.some(s=>String(s.id)===id));
 const natural=sorted.filter(c=>c.reviewed&&c.natural.includes(id));
 let html=hero(s.name,'Identidade '+id+' · definição compartilhada entre classes.',suggestion('Skill: '+s.name,'Habilidade '+id+' — '+s.name+'\nMudança sugerida:\nRacional:'),'Habilidade');
 if(f)html+='<div class="panel"><span class="tag '+(f.designScope==='source_policy_only'?'warn':'ok')+'">'+e(scopes[f.designScope])+'</span><h2>'+e(magnitude(f))+'</h2><p>'+e(f.reason)+'</p><p>Gate: '+e(f.gate)+(f.designScope==='source_policy_only'?' · sem concessão aprovada':' · 0 MP · sem ação')+'.</p><a href="#buffs">Família e providers</a></div>';
 else if(inv)html+='<div class="note">'+e(inv.reason)+'</div>';
 const approved=approvedEffect(id);
 if(approved&&!f)html+='<div class="panel"><span class="tag ok">Design aprovado</span><p>'+e(approved)+'</p></div>';
 const ranks=D.sourceStats?.[id]??{};
 if(Object.keys(ranks).length){
  html+='<h2>Valores originais por rank</h2><p>Referência C6; potência não é dano final. Não substitui conversões, ajustes aprovados ou o balanceamento de partida.</p><div class="table-scroll"><table><thead><tr><th>Rank</th><th>Potência / MP / cooldown</th><th>Operações de atributo</th></tr></thead><tbody>'+Object.keys(ranks).map(rank=>'<tr><td>'+e(rank)+'</td><td>'+e(sourceMetrics(id,rank,'active')||'—')+'</td><td>'+e(sourceMetrics(id,rank,'passive')||'—')+'</td></tr>').join('')+'</tbody></table></div>';
 }
 if(s.design)html+='<div class="panel"><h3>Especialização de design</h3><p>'+e(s.design.canonicalRef||s.design.kind||'Talento compartilhado registrado nas reconciliações.')+'</p>'+talents.filter(c=>c.talentArmorVariants?.[id]).map(c=>'<p>'+e(c.name)+' · '+e(talentMeta(c,id))+'</p>').join('')+'</div>';
 for(const [k,desc] of Object.entries(s.description||{}))html+='<h2>'+e(k)+' · descrição de referência</h2><p>'+e(desc)+'</p>';
 function links(title,arr){return '<h2>'+title+'</h2>'+(arr.length?'<div class="pills">'+arr.map(c=>'<a class="pill" href="#class/'+c.id+'">'+e(c.name)+'</a>').join('')+'</div>':'<p>Nenhum registro nesta categoria.</p>')}
 html+=links('Ofertas de talento revisadas',talents)+links('Barra de referência',actions)+links('Passivas naturais registradas',natural)+links('Aquisição direta na fonte',directly);
 return html;
}
function skills(){
 return hero('Catálogo de habilidades','As identidades são compartilhadas por ID; especializações únicas têm uma chave de design.')+'<input id="skillSearch" class="search-wide" type="search" aria-label="Filtrar catálogo" placeholder="Nome ou ID da habilidade"><div id="skillResults"></div>';
}
function renderSkillList(){
 const result=document.querySelector('#skillResults'), input=document.querySelector('#skillSearch');if(!result||!input)return;
 const q=input.value.trim().toLowerCase();
 const items=Object.entries(S).filter(([id,s])=>(id+' '+s.name+' '+(s.aliases||[]).join(' ')).toLowerCase().includes(q)).sort((a,b)=>a[1].name.localeCompare(b[1].name));
 result.innerHTML='<p>'+items.length+' identidades</p><div class="table-scroll"><table><thead><tr><th>ID</th><th>Habilidade</th><th>Regra de design</th></tr></thead><tbody>'+items.map(([id,s])=>'<tr><td>'+e(id)+'</td><td>'+skillLink(id)+'</td><td>'+e(P.fallbacks[id]?scopes[P.fallbacks[id].designScope]:s.design?'Especialização de design':'Veja a classe e a aquisição')+'</td></tr>').join('')+'</tbody></table></div>';
}
function rules(){
 return hero('Regras e decisões','Arquitetura compartilhada, histórico e referências técnicas.')+'<div class="race-grid">'+[
 ['Princípios','docs/design/principles.md','Regras fundamentais de design.'],['Histórico de decisões','docs/history/decisions.md','Registro das aprovações e revisões.'],['Regras compartilhadas','Shared/global-design-rules.json','Fonte canônica da precedência.'],['Reconciliação de fighters','Shared/fighter-reconciliation-rules.json','Talentos e exclusões aprovadas.'],['Balanceamento','docs/balance/backlog.md','Pendências numéricas e validação futura.'],['Handoff','docs/maintenance/handoff.md','Continuação de design e escopo de implementação.'],['Mapa de arquivos','docs/maintenance/path-map.json','Caminhos migrados.'],['Equipamentos','fighter-gear.tsv','Catálogo de referência preservado.']
 ].map(([title,path,desc])=>'<article class="panel"><h3><a href="'+REPO+'/blob/main/'+path+'">'+title+' ↗</a></h3><p>'+desc+'</p></article>').join('')+'</div>';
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
 root.innerHTML=section==='class'&&C[id]?classPage(C[id]):section==='skill'?skillPage(id):section==='skills'?skills():section==='buffs'?buffs():section==='rules'?rules():overview();
 document.body.classList.toggle('hide-source-ranks',!showSourceRanks);
 const rankVisibility=document.querySelector('#rankVisibility');
 if(rankVisibility)rankVisibility.addEventListener('change',()=>{showSourceRanks=rankVisibility.checked;document.body.classList.toggle('hide-source-ranks',!showSourceRanks)});
 for(const select of document.querySelectorAll('[data-stage-weapon]'))select.addEventListener('change',()=>{
  const c=cls(select.dataset.stageWeapon), kit=select.closest('.stage-kit');
  kit.querySelector('.compact-keys').innerHTML=compactKeys(c,select.value);
  kit.querySelector('.stage-bar-detail').innerHTML=renderBar(c,select.value);
 });
 for(const select of document.querySelectorAll('[data-family-branch]')){applyBranchSelection(select);select.addEventListener('change',()=>applyBranchSelection(select))}
 if(section==='class'&&C[id]?.reviewed){const select=document.querySelector('#barWeapon');if(select)select.addEventListener('change',()=>{document.querySelector('#classBar').innerHTML=renderBar(C[id],select.value)})}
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
