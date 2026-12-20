'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const dir=path.resolve(__dirname,'../..');
const mock={innerHTML:'',value:'',addEventListener(){}};
const sandbox={window:{addEventListener(){},scrollTo(){}},document:{body:{classList:{toggle(){}}},querySelector(){return mock},querySelectorAll(){return []}},location:{hash:'#classes'}};
vm.createContext(sandbox);
vm.runInContext(fs.readFileSync(path.join(dir,'_site/data.js'),'utf8'),sandbox);
vm.runInContext(fs.readFileSync(path.join(dir,'wiki/app.js'),'utf8'),sandbox);
const evalJS=s=>vm.runInContext(s,sandbox);
const html=evalJS('overview()');
assert.equal((html.match(/class="timeline-stage"/g)||[]).length,27);
assert.equal((html.match(/class="transition-card"/g)||[]).length,0);
assert(html.includes('data-branch-class="1"')&&html.includes('data-branch-class="4"')&&html.includes('data-branch-class="7"'));
assert(html.includes('icons/skills/3.png')&&html.includes('icons/gear/68.png'));
assert(html.includes('C2 ref.')&&html.includes('Lv 40'));
for(const id of [0,31,7,35]){
 for(const weapon of ['','Sword','Dagger','Bow','Polearm']){
  const bar=evalJS('renderBar(C['+id+'],'+JSON.stringify(weapon)+')');
  const count=evalJS('C['+id+'].bar.filter(g=>[...g.tap,...g.hold].some(s=>!'+JSON.stringify(weapon)+'||!s.weapons?.length||s.weapons.includes('+JSON.stringify(weapon)+'))).length');
  assert.equal((bar.match(/class="key"/g)||[]).length,count);
  assert(!bar.includes('Livre')&&!bar.includes('class="bar-mode empty"'));
  if(id===0&&weapon==='Dagger'){assert(bar.includes('Mortal Blow'));assert(!bar.includes('Power Strike'))}
 }
}
const detail=evalJS('classPage(C[88])');
assert.equal((detail.match(/class="timeline-stage"/g)||[]).length,4);
assert(detail.includes('classBar'));
for(const id of evalJS('Object.keys(C).filter(id=>C[id].reviewed)')){
 const levels=evalJS('rankEvents(C['+id+']).map(x=>x.lv)');
 assert.deepStrictEqual(Array.from(levels),Array.from(levels).sort((a,b)=>a-b));
}
console.log('Wiki UI: 27 stages, no duplicated transition panels, icons, chronology, 20 weapon previews, class detail passed');
assert(html.includes('Design aprovado')&&html.includes('Fonte</b>'));
assert(evalJS('approvedEffect(256)')==='+2 Accuracy · 0 MP');
assert(evalJS('approvedEffect(77,2)').includes('6 percent P.Atk'));
assert(evalJS('sourceMetrics(1,1,"active")').includes('Potência 431'));
assert(evalJS('sourceMetrics(1,1,"active")').includes('CD 13s'));
assert(evalJS('skillPage("1")').includes('Valores originais por rank'));
const version=fs.readFileSync(path.join(dir,'_site/version.txt'),'utf8').trim();
assert(/^[a-f0-9]{12}$/.test(version));
const shell=fs.readFileSync(path.join(dir,'_site/index.html'),'utf8');
for(const asset of ['data.js','app.js','styles.css'])assert(shell.includes(asset+'?v='+version));
assert(shell.includes('versão '+version));
console.log('Numeric evidence, approved precedence and cache version passed');
assert(shell.includes('id="classNavigation"'));
assert(shell.includes('id="toggleClasses"')&&shell.includes('aria-expanded="true"'));
assert(!fs.readFileSync(path.join(dir,'wiki/styles.css'),'utf8').includes('.atlas-view aside{display:none}'));
assert(evalJS('navigationOpen')===true);
console.log('Class navigation visible by default');
assert.equal((html.match(/class="stage-kit"/g)||[]).length,27);
assert(detail.indexOf('id="classBar"')<detail.indexOf('id="class-timeline"'));
for(const id of ['class-kit','class-talents','class-gear','class-passives','class-timeline'])assert(detail.includes('id="'+id+'"'));
console.log('Integrated class bar, talents, equipment, passives and timeline passed');
// Comparison and lineage inheritance are presentation-only, not new grants.
assert(html.includes('data-family-branch="0"')&&html.includes('data-family-branch="31"'));
assert(html.includes('id="rankVisibility"')&&detail.includes('id="rankVisibility"'));
assert(html.includes('reference-ranks')&&html.includes('reference-only-row'));
assert.equal((html.match(/class="talent-choice"/g)||[]).length,25);
assert(!evalJS('timelineStage(C[0])').includes('Escolha 1 de'));
assert(evalJS('timelineStage(C[1])').includes('Escolha 1 de 3'));
for(const id of evalJS('Object.keys(C).filter(id=>C[id].reviewed)')){
 assert(evalJS('stageChanges(C['+id+']).added.length+stageChanges(C['+id+']).inherited.length===C['+id+'].slots.length'));
 assert(evalJS('stageChanges(C['+id+']).newPassives.length+stageChanges(C['+id+']).inheritedPassives.length===new Set(C['+id+'].natural).size'));
}
assert(evalJS('classPage(C[1])').includes('Dependem da seleção de talento'));
assert(evalJS('classPage(C[1])').includes('Fallbacks compartilhados'));
assert(!html.includes('Saem ou mudam')&&!html.includes('Entram ou mudam'));
const nodes=[{dataset:{branchClass:'1'}},{dataset:{branchClass:'4'}},{dataset:{branchClass:'7'}}];
let focused=false;
const group={children:nodes,classList:{toggle(_key,val){focused=val}}};
const select={dataset:{familyBranch:'0'},value:'4',closest(){return {querySelector(){return group}}}};
sandbox.testSelect=select;
evalJS('applyBranchSelection(testSelect)');
assert(focused&&nodes[0].hidden&&!nodes[1].hidden&&nodes[2].hidden);
assert(evalJS('overview()').includes('value="4" selected'));
select.value='';evalJS('applyBranchSelection(testSelect)');
assert(!focused&&nodes.every(x=>!x.hidden));
console.log('Branch focus, rank visibility, exclusive talent cards and inheritance deltas passed');

assert.equal((html.match(/class="tattoo-milestone"/g)||[]).length,27);
assert(html.includes('icons/dyes/etc_str_hena_i00.png')&&html.includes('icons/dyes/etc_str_hena_i02.png'));
assert.equal(evalJS('tattooOptions(C[0],5).length'),8);
assert.equal(evalJS('tattooOptions(C[1],10).length'),16);
assert.equal(evalJS('tattooOptions(C[5],20).length'),24);
assert.equal(evalJS('tattooOptions(C[90],30).length'),32);
assert(evalJS('compactKeys(C[1])').includes('Por arma'));
assert(!evalJS('compactKeys(C[1],"Sword")').includes('Wild Sweep'));
assert(!evalJS('compactKeys(C[1],"Polearm")').includes('Power Smash'));
assert(evalJS('compactKeys(C[1],"Sword")').includes('Power Smash'));
assert(evalJS('compactKeys(C[1],"Polearm")').includes('Wild Sweep'));
assert(evalJS('timelineStage(C[4])').includes('Equipamento D')&&evalJS('timelineStage(C[4])').includes('Brigandine Shield'));
assert(evalJS('classPage(C[90])').includes('id="class-tattoos"'));
console.log('Neutral tree, compact passives, visible equipment, verified tattoos and weapon-selected actions passed');


assert(!html.includes('>Livre<')&&!html.includes('class="mini-key vacant"'));
assert.equal(evalJS('compactKeys(C[4]).match(/class="mini-key"/g).length'),3);
assert(!evalJS('compactKeys(C[4])').includes('mini-aux'));
assert(!evalJS('renderBar(C[4])').includes('Atalhos auxiliares'));
assert(!evalJS('gearCards(C[92],"S")').includes('Imperial Crusader'));
assert(evalJS('gearCards(C[88],"S")').includes('Imperial Crusader'));
assert(evalJS('gearCards(C[90],"S")').includes('Imperial Crusader'));
assert(evalJS('talentName(C[89],"talent:adaptive-armor-mastery:warrior")')==='Light Armor Mastery');
assert(evalJS('talentName(C[88],"talent:adaptive-armor-mastery:warrior")')==='Armor Mastery (Light/Heavy)');
console.log('Occupied-only bars, armor restrictions, and contextual shared talent passed');
