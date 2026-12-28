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
const equipment=evalJS('overview("equipment")'), tattoos=evalJS('overview("tattoos")');
assert.equal((html.match(/class="timeline-stage"/g)||[]).length,38);
assert.equal((html.match(/class="transition-card"/g)||[]).length,0);
assert(html.includes('data-branch-class="1"')&&html.includes('data-branch-class="4"')&&html.includes('data-branch-class="7"'));
assert(html.includes('icons/skills/3.png')&&equipment.includes('icons/gear/68.png'));
assert(html.includes('Original acquisition')&&html.includes('Lv 40'));
for(const id of [0,31,7,35]){
 for(const weapon of ['','Sword','Dagger','Bow','Polearm']){
  const bar=evalJS('renderBar(C['+id+'],'+JSON.stringify(weapon)+')');
  const count=evalJS('C['+id+'].bar.filter(g=>[...g.tap,...g.hold].some(s=>!'+JSON.stringify(weapon)+'||!s.weapons?.length||s.weapons.includes('+JSON.stringify(weapon)+'))).length');
  assert.equal((bar.match(/class="key"/g)||[]).length,count);
  assert(!bar.includes('>Free<')&&!bar.includes('class="bar-mode empty"'));
  if(id===0&&weapon==='Dagger'){assert(bar.includes('Mortal Blow'));assert(!bar.includes('Power Strike'))}
 }
}
assert(!evalJS('compactBar(C[31])').includes('Bindings require review'));
assert(evalJS('renderBar(C[31],"Sword")').includes('Power Strike'));
assert(evalJS('renderBar(C[31],"Dagger")').includes('Mortal Blow'));
assert(evalJS('renderBar(C[31],"Bow")').includes('Power Shot'));
assert(!evalJS('renderBar(C[31],"Polearm")').includes('Power Strike'));
assert(evalJS('renderBar(C[31],"Polearm")').includes('Drain Health'));
assert(evalJS('renderBar(C[7],"Dagger")').includes('Bleed'));
const detail=evalJS('classPage(C[88])');
assert.equal((detail.match(/class="timeline-stage"/g)||[]).length,4);
assert(detail.includes('classBar'));
for(const id of evalJS('Object.keys(C).filter(id=>C[id].reviewed)')){
 const levels=evalJS('rankEvents(C['+id+']).map(x=>x.lv)');
 assert.deepStrictEqual(Array.from(levels),Array.from(levels).sort((a,b)=>a-b));
}
console.log('Wiki UI: 38 stages, no duplicated transition panels, icons, chronology, 20 weapon previews, class detail passed');
assert(html.includes('Approved design')&&html.includes('Source</b>'));
assert(evalJS('approvedEffect(256)')==='+2 Accuracy · 0 MP');
assert(evalJS('approvedEffect(77,2)').includes('12 percent P.Atk'));
assert(evalJS('approvedEffect(91,2)').includes('12 percent P.Def'));
assert(evalJS('approvedEffect(99,2)').includes('12 percent bow physical attack speed'));
assert(evalJS('sourceMetrics(1,1,"active")').includes('Power 431'));
assert(evalJS('sourceMetrics(1,1,"active")').includes('CD 13s'));
assert(evalJS('skillPage("1")').includes('Original values by rank'));
const version=fs.readFileSync(path.join(dir,'_site/version.txt'),'utf8').trim();
assert(/^[a-f0-9]{12}$/.test(version));
const shell=fs.readFileSync(path.join(dir,'_site/index.html'),'utf8');
for(const asset of ['data.js','app.js','styles.css'])assert(shell.includes(asset+'?v='+version));
assert(shell.includes('version '+version));
console.log('Numeric evidence, approved precedence and cache version passed');
assert(shell.includes('id="classNavigation"'));
assert(shell.includes('id="toggleClasses"')&&shell.includes('aria-expanded="true"'));
assert(!fs.readFileSync(path.join(dir,'wiki/styles.css'),'utf8').includes('.atlas-view aside{display:none}'));
assert(evalJS('navigationOpen')===true);
console.log('Class navigation visible by default');
assert.equal((html.match(/class="stage-kit"/g)||[]).length,38);
assert(detail.indexOf('id="classBar"')<detail.indexOf('id="class-timeline"'));
for(const id of ['class-kit','class-talents','class-passives','class-timeline'])assert(detail.includes('id="'+id+'"'));
console.log('Integrated class bar, talents, equipment, passives and timeline passed');
// Comparison and lineage inheritance are presentation-only, not new grants.
assert(html.includes('data-family-branch="0"')&&html.includes('data-family-branch="31"'));
assert(html.includes('id="rankVisibility"')&&detail.includes('id="rankVisibility"'));
assert(html.includes('reference-ranks')&&html.includes('reference-only-row'));
assert.equal((html.match(/class="talent-choice"/g)||[]).length,35);
assert(!evalJS('timelineStage(C[0])').includes('Choose 1 of'));
assert(evalJS('timelineStage(C[1])').includes('Choose 1 of 3'));
for(const id of evalJS('Object.keys(C).filter(id=>C[id].reviewed)')){
 assert(evalJS('stageChanges(C['+id+']).added.length+stageChanges(C['+id+']).inherited.length===C['+id+'].slots.length'));
 assert(evalJS('stageChanges(C['+id+']).newPassives.length+stageChanges(C['+id+']).inheritedPassives.length===new Set(C['+id+'].natural).size'));
}
assert(evalJS('classPage(C[1])').includes('Require talent selection'));
assert(evalJS('classPage(C[1])').includes('Shared passives'));
assert(!html.includes('Removed or changed')&&!html.includes('Added or changed'));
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

assert.equal((tattoos.match(/class="tattoo-milestone"/g)||[]).length,38);
assert(tattoos.includes('icons/dyes/etc_str_hena_i00.png')&&tattoos.includes('icons/dyes/etc_str_hena_i02.png'));
assert.equal(evalJS('tattooOptions(C[0],5).length'),8);
assert.equal(evalJS('tattooOptions(C[1],10).length'),16);
assert.equal(evalJS('tattooOptions(C[5],20).length'),24);
assert.equal(evalJS('tattooOptions(C[90],30).length'),32);
assert(evalJS('compactKeys(C[1])').includes('By weapon'));
assert(!evalJS('compactKeys(C[1],"Sword")').includes('Wild Sweep'));
assert(!evalJS('compactKeys(C[1],"Polearm")').includes('Power Smash'));
assert(evalJS('compactKeys(C[1],"Sword")').includes('Power Smash'));
assert(evalJS('compactKeys(C[1],"Polearm")').includes('Wild Sweep'));
assert(evalJS('itemStage(C[4],"equipment")').includes('Equipment D')&&evalJS('itemStage(C[4],"equipment")').includes('Brigandine Shield'));
assert(evalJS('classPage(C[90],"tattoos")').includes('tattoo-milestone'));
console.log('Neutral tree, compact passives, visible equipment, verified tattoos and weapon-selected actions passed');


assert(!html.includes('>Free<')&&!html.includes('class="mini-key vacant"'));
assert.equal(evalJS('compactKeys(C[4]).match(/class="mini-key"/g).length'),4);
assert(evalJS('compactKeys(C[4])').includes('mini-aux'));
assert(evalJS('renderBar(C[4])').includes('Auxiliary keys'));
assert(evalJS('renderBar(C[4])').includes('Deflect Arrow'));
assert(!evalJS('gearCards(C[92],"S")').includes('Imperial Crusader'));
assert(evalJS('gearCards(C[88],"S")').includes('Imperial Crusader'));
assert(evalJS('gearCards(C[90],"S")').includes('Imperial Crusader'));
assert(evalJS('talentName(C[89],"talent:adaptive-armor-mastery:warrior")')==='Light Armor Mastery');
assert(evalJS('talentName(C[88],"talent:adaptive-armor-mastery:warrior")')==='Armor Mastery (Light/Heavy)');
console.log('Approved auxiliary talent slot, armor restrictions, and contextual shared talent passed');

// Progression layers resolve the same reviewed tree, without mixed content.
for(const layer of [equipment,tattoos]){
 assert.equal((layer.match(/class="timeline-stage item-stage"/g)||[]).length,38);
 assert(!layer.includes('class="stage-kit"')&&!layer.includes('reference-ranks')&&!layer.includes('rankVisibility'));
}
assert(!html.includes('timeline-equipment')&&!html.includes('tattoo-milestone'));
assert(!equipment.includes('tattoo-milestone')&&!tattoos.includes('timeline-equipment'));
assert(equipment.includes('Equipment S')&&equipment.includes('Equipment NG'));
assert(evalJS('showSourceRanks')===false);
assert(html.includes('value="new" selected')&&html.includes('Include projected rank progression'));
assert(evalJS('classPage(C[92],"equipment")').includes('Draconic Bow'));
assert(!evalJS('classPage(C[92],"equipment").split("Equipment S").at(-1)').includes('Imperial Crusader'));
assert(!evalJS('classPage(C[88],"tattoos")').includes('classBar'));
for (const id of evalJS('Object.keys(C).filter(id => C[id].reviewed)')) {
 const classBar = evalJS('classPage(C['+id+'])').split('id="classBar"')[1].split('</section>')[0];
 const keycaps = classBar.split('<details')[0];
 const expected = evalJS('C['+id+'].bar.filter(g => g.tap.length || g.hold.length).length');
 assert.equal((keycaps.match(/<kbd>/g)||[]).length, expected);
 assert.equal((keycaps.match(/class="mini-icons"><img /g)||[]).length, expected);
}
for (const id of [34,107]) {
 const keys = evalJS('compactKeys(C['+id+'])').split('mini-aux')[1];
 const bar = evalJS('renderBar(C['+id+'])');
 for (const [group, iconId] of [['Fighter Core',274],['Melee Sustain',310],
                                ['Mage Core',273],['Elemental/AoE Defense',309]]) {
  assert(keys.includes(group) && keys.includes('icons/skills/'+iconId+'.png'));
 }
 assert(bar.includes('Dance of Fire') && bar.includes('href="#skill/274"'));
 assert.equal(bar.includes('Dance of Siren'),id===107);
 assert(!bar.includes('Dance of Light') && !bar.includes('Decision #'));
}
console.log('All reviewed class pages have keycaps and both dancer classes show their source dance icons');
assert(shell.includes('lang="en"')&&!shell.includes('lang="pt-BR"'));
assert(!/[ãõçáéíóúâêôà]|\b(?:não|habilidades|decisão|fonte|equipamento|passivas)\b/i.test([html,equipment,tattoos,detail,evalJS('buffs()'),evalJS('rules()'),evalJS('skills()'),evalJS('skillPage("1")'),shell].join(' ')));
sandbox.location.hash='#class/4/equipment';
assert(evalJS('activeTab()')==='equipment'&&evalJS('classHref(C[7])')==='#class/7/equipment');
sandbox.location.hash='#classes/tattoos';
assert(evalJS('activeTab()')==='tattoos');
console.log('Separated progression tabs, default compact skill view, English copy, deep links and preserved gear eligibility passed');

// Historical fallback audits must not hide later approved natural passives.
const passiveSection=id=>evalJS('classPage(C['+id+'],"skills")').match(/<section id="class-passives"[\s\S]*?<\/section>/)[0];
for(const cid of [9,24,37,92,102,109]){
 const section=passiveSection(cid);
 for(const sid of [303,415])assert(section.includes('href="#skill/'+sid+'"'),cid+' omits natural '+sid);
 assert.equal(section.includes('href="#skill/416"'),![37,109].includes(cid));
}
for(const sid of [415,416]){
 const page=evalJS('skillPage("'+sid+'")');
 assert(page.includes('Natural passive · reviewed design'));
 assert(!page.includes('no approved grant')&&!page.includes('Source policy · no grant'));
 assert(evalJS('approvedEffect('+sid+',2)').startsWith('20 '));
}
assert(evalJS('skillPage("72")').includes('Source policy · no grant'));
assert(evalJS('skillPage("72")').includes('no approved grant'));
assert.equal(evalJS('approvedEffect(72,1)'),null);
const buffsPage=evalJS('buffs()');
assert(buffsPage.includes('Current stacking rules')&&buffsPage.includes('Confirmed suppression pairs'));
assert(buffsPage.includes('href="#skill/77">Attack Aura</a> is suppressed only by active <a href="#skill/1068">Might</a>'));
assert(buffsPage.includes('href="#skill/91">Defense Aura</a> is suppressed only by active <a href="#skill/1040">Shield</a>'));
assert(buffsPage.includes('href="#skill/99">Rapid Shot</a> stacks with <a href="#skill/1086">Haste</a>'));
assert(!buffsPage.includes('Best eligible fallback applies')&&!buffsPage.includes('Suppresses matching effect family'));
assert(evalJS('skillPage("99")').includes('Stacks with Haste (1086).'));
assert(!evalJS('skillPage("99")').includes('Suppressed only by Haste'));
assert(evalJS('skillPage("197")').includes('Other provider interactions require individual review.'));
for(const sid of [313,354]){
 const page=evalJS('skillPage("'+sid+'")');
 assert(page.includes('historical legacy description')&&page.includes('may contain superseded inputs, effects or stacking rules'));
 assert(!page.includes('· reference description'));
}
assert(evalJS('skillPage("303")').includes('Historical source audit'));
console.log('Current stacking pairs, resource passive visibility, source-only scope and historical-description precedence passed');

assert(evalJS('renderBar(C[100])').includes('Physical Defense'));
assert(evalJS('renderBar(C[100])').includes('icons/skills/305.png'));
assert(evalJS('renderBar(C[100])').includes('Evolves Sword Symphony'));
assert(evalJS('renderBar(C[101],"Dagger")').includes('Focus Chance'));
assert(evalJS('classPage(C[100])').includes('25% less Song of Silence cooldown'));
console.log('Reviewed Elf song groups, dagger stances and selected talents passed');
