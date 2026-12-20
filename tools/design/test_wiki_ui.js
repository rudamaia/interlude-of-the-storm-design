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
assert.equal((html.match(/class="transition-card"/g)||[]).length,25);
assert(html.includes('Human Fighter → Warrior')&&html.includes('Human Fighter → Human Knight')&&html.includes('Human Fighter → Rogue'));
assert(html.includes('icons/skills/3.png')&&html.includes('icons/gear/68.png'));
assert(html.includes('C2 ref.')&&html.includes('Lv 40'));
for(const id of [0,31,7,35]){
 for(const weapon of ['','Sword','Dagger','Bow','Polearm']){
  const bar=evalJS('renderBar(C['+id+'],'+JSON.stringify(weapon)+')');
  assert.equal((bar.match(/class="key"/g)||[]).length,9);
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
console.log('Wiki UI: 27 stages, 25 gates, icons, chronology, 20 weapon previews, class detail passed');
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
