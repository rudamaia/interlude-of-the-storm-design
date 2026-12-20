'use strict';
const D=window.DESIGN, C=D.classes, S=D.skills, P=D.policy;
const root=document.querySelector('main'), tree=document.querySelector('#tree'), search=document.querySelector('#search');
const REPO='https://github.com/rudamaia/interlude-of-the-storm-design';
const races={HUMAN:'Human',ELF:'Elf',DARK_ELF:'Dark Elf',ORC:'Orc',DWARF:'Dwarf'};
const e=v=>String(v??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
const cls=k=>C[String(k)];
const name=k=>S[String(k)]?.name??'Skill #'+k;
const skillLink=(id,extra='')=>'<a '+(extra?'class="'+extra+'" ':'')+'href="#skill/'+encodeURIComponent(id)+'">'+e(name(id))+'</a>';
const classLink=c=>'<a href="#class/'+c.id+'">'+e(c.name)+'</a>';
const status=c=>'<span class="tag '+(c.reviewed?'ok':'warn')+'">'+(c.reviewed?'Design revisado':'Fonte · não revisado')+'</span>';
const sorted=Object.values(C).sort((a,b)=>a.name.localeCompare(b.name));
const children=id=>sorted.filter(c=>c.parent===id);
const current=()=>decodeURIComponent(location.hash.slice(1)||'classes').split('/');
let filter='all';
const issue=(subject,body)=>REPO+'/issues/new?title='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body+'\n\nDecisão de referência: #292');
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
function overview(){
 let html=hero('Progressão de classes','Explore linhagens, talentos, habilidades e regras compartilhadas por toda a árvore.');
 html+='<div class="stats"><div class="stat"><strong>'+D.counts.classes+'</strong><span>Classes no catálogo</span></div><div class="stat"><strong>'+D.counts.reviewed+'</strong><span>Designs revisados</span></div><div class="stat"><strong>'+D.counts.sourceSkills+'</strong><span>Identidades de habilidade na fonte</span></div></div>';
 html+='<div class="note">Verde indica design revisado, não implementação validada. As demais classes representam somente aquisição de referência. <a href="#buffs">Decisão #292 — self buffs compartilhados</a>.</div><h2>Linhagens</h2><div class="race-grid">';
 for(const [id,label] of Object.entries(races)){
 const leaves=sorted.filter(c=>c.race===id&&!children(c.id).length);
 html+='<section class="race-card"><h3>'+label+'</h3>'+leaves.map(c=>'<div class="route">'+c.ancestry.map((k,i)=>{const a=cls(k);return (i?'<span class="arrow">›</span>':'')+'<a class="'+(a.reviewed?'reviewed':'')+'" href="#class/'+a.id+'">'+e(a.name)+'</a>'}).join('')+'</div>').join('')+'</section>';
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
  if(!variants.length)return '<div class="bar-mode empty"><span class="mode-label">'+(kind==='tap'?'Pressionar':'Segurar')+'</span><small>'+(group[kind].length?'Indisponível com '+e(weapon):'—')+'</small></div>';
  return '<div class="bar-mode"><span class="mode-label">'+(kind==='tap'?'Pressionar':'Segurar')+'</span>'+variants.map(s=>{
   const charges=s.minCharges!=null||s.maxCharges!=null?(s.maxCharges==null?s.minCharges+'+ cargas':s.minCharges===s.maxCharges?s.minCharges+' cargas':(s.minCharges??0)+'–'+s.maxCharges+' cargas'):null;
   const detail=[s.weapons?.join(' / '),charges,s.talent?'Requer talento selecionado':null,s.decision?'Decisão #'+s.decision:'Base legada'].filter(Boolean).join(' · ');
   return '<div class="bar-variant">'+(s.id?(s.label&&s.label!==name(s.id)?'<a href="#skill/'+encodeURIComponent(s.id)+'">'+e(s.label)+'</a>':skillLink(s.id)):'<strong>'+e(s.label)+'</strong>')+'<small>'+e(detail)+'</small></div>';
  }).join('')+'</div>';
 }
 function group(g){
  return '<section class="slot '+(!g.tap.length&&!g.hold.length?'vacant':'')+'"><header><span class="key">'+e(g.key)+'</span>'+(!g.tap.length&&!g.hold.length?'<small>Livre</small>':'')+'</header>'+mode(g,'tap')+(g.hold.length?mode(g,'hold'):'')+'</section>';
 }
 return '<div class="slot-grid main-bar">'+c.bar.slice(0,5).map(group).join('')+'</div><h3 class="bar-heading">Atalhos auxiliares</h3><div class="slot-grid aux-bar">'+c.bar.slice(5).map(group).join('')+'</div>';
}
function classPage(c){
 const path=c.ancestry.map(k=>classLink(cls(k))).join(' <span>›</span> ');
 let html='<div class="crumb">'+path+'</div>'+hero(c.name,(races[c.race]||c.race)+' · '+(c.reviewed?'Progressão de design e reconciliações aprovadas.':'Árvore fonte; as decisões de MOBA desta classe ainda não foram revisadas.'),'<div class="actions">'+suggestion('Design: '+c.name,'Classe #'+c.id+' — '+c.name+'\nMudança sugerida:\nRacional:')+'</div>','Classe '+c.id)+status(c);
 html+='<h2>Progressão</h2><div class="progress">'+c.ancestry.map(k=>{const a=cls(k);return '<div class="step"><div class="lvl">'+(a.reviewed?'Nível '+a.level:'Etapa '+(a.ancestry.length))+'</div><strong>'+classLink(a)+'</strong><small>'+ (a.reviewed?(a.level===1?'Nível 5 · Tattoo':'Nível '+a.tier+' · talento'): 'Referência fonte')+'</small></div>'}).join('')+'</div>';
 const next=children(c.id);if(next.length)html+='<h2>Próximas classes</h2><div class="pills">'+next.map(a=>'<a class="pill" href="#class/'+a.id+'">'+e(a.name)+'</a>').join('')+'</div>';
 if(c.reviewed){
  html+='<h2>Equipamento</h2><div class="pills">'+[...c.weapons,...c.armor,'Shield: '+c.shield].map(v=>'<span class="pill">'+e(v)+'</span>').join('')+'</div><h2>Talentos ao longo da build</h2>';
  for(const k of c.ancestry){const a=cls(k);if(!a.reviewed)continue;html+='<div class="panel" style="margin-bottom:10px"><h3>Nível '+a.tier+' · '+e(a.name)+'</h3>'+(a.level===1?'<p>Tattoo · nenhum talento de classe.</p>':'<p>Escolher um; escolha permanece após evolução.</p>'+pills(a.talents))+'</div>'}
  html+='<h2>Barra de habilidades</h2><p>Uma posição por tecla. Variantes dependem da arma, cargas ou tempo de pressão. Tap e Hold têm cooldowns independentes.</p>';
  if(c.weapons.length>1)html+='<label class="weapon-filter">Arma equipada <select id="barWeapon"><option value="">Todas as variantes</option>'+c.weapons.map(w=>'<option value="'+e(w)+'">'+e(w)+'</option>').join('')+'</select></label>';
  html+='<div id="classBar">'+renderBar(c)+'</div>';
  html+='<h2>Passivas naturais</h2><p>Registro de passivas da classe, com os fallbacks naturais reconciliados. Não confundir aquisição fonte com concessão automática.</p>'+pills([...new Set(c.natural)]);
  if(c.fallbacks.length)html+='<h2>Fallbacks compartilhados</h2><p>Zero MP e nenhum botão. Talentos continuam exigindo seleção. Equipamento e rank continuam condicionando o efeito.</p>'+pills(c.fallbacks)+'<p><a href="#buffs">Ver as famílias de supressão →</a></p>';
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
 if(f)html+='<div class="panel"><span class="tag ok">'+e(scopes[f.designScope])+'</span><h2>'+e(magnitude(f))+'</h2><p>'+e(f.reason)+'</p><p>Gate: '+e(f.gate)+' · 0 MP · sem ação.</p><a href="#buffs">Família e providers</a></div>';
 else if(inv)html+='<div class="note">'+e(inv.reason)+'</div>';
 if(s.design)html+='<div class="panel"><h3>Especialização de design</h3><p>'+e(s.design.canonicalRef||s.design.kind||'Talento compartilhado registrado nas reconciliações.')+'</p></div>';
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
function render(){
 const [section,id]=current();
 for(const a of document.querySelectorAll('.top nav a')){const active=a.getAttribute('href')==='#'+(section==='class'?'classes':section==='skill'?'skills':section);if(active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}
 root.innerHTML=section==='class'&&C[id]?classPage(C[id]):section==='skill'?skillPage(id):section==='skills'?skills():section==='buffs'?buffs():section==='rules'?rules():overview();
 if(section==='class'&&C[id]?.reviewed){const select=document.querySelector('#barWeapon');if(select)select.addEventListener('change',()=>{document.querySelector('#classBar').innerHTML=renderBar(C[id],select.value)})}
 if(section==='skills'){renderSkillList();document.querySelector('#skillSearch').addEventListener('input',renderSkillList)}
 showTree();window.scrollTo(0,0);
}
search.addEventListener('input',showTree);
for(const b of document.querySelectorAll('[data-filter]'))b.addEventListener('click',()=>{filter=b.dataset.filter;for(const a of document.querySelectorAll('[data-filter]'))a.setAttribute('aria-pressed',String(a===b));showTree()});
window.addEventListener('hashchange',render);render();
