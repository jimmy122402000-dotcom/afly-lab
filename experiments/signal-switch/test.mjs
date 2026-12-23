import fs from 'node:fs';import assert from 'node:assert/strict';import vm from 'node:vm';
class Node {constructor(){this.style={};this.events={};this.children=[];this.firstChild={textContent:''};this.textContent='';this.className=''}addEventListener(e,fn){this.events[e]=fn}appendChild(x){this.children.push(x)}setAttribute(){}click(){this.events.click?.()}}
const nodes=new Map();const doc={documentElement:{},events:{},getElementById(id){if(!nodes.has(id))nodes.set(id,new Node());return nodes.get(id)},createElement(){return new Node()},addEventListener(e,f){this.events[e]=f}};
let now=0,frameFunc,seed=13;let math=Object.create(Math);math.random=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const sandbox={document:doc,performance:{now:()=>now},requestAnimationFrame:f=>{frameFunc=f;return 1},cancelAnimationFrame:()=>{frameFunc=null},Math:math};
const code=fs.readFileSync(new URL('index.html',import.meta.url),'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];vm.createContext(sandbox);vm.runInContext(code,sandbox);
const el=id=>doc.getElementById(id),cells=el('grid').children;const target=()=>cells.find(b=>b.className.includes('target')), trap=()=>cells.find(b=>b.className.includes('trap'));
assert.equal(cells.length,9);el('start').click();assert.ok(target());assert.ok(trap());
target().click();assert.equal(el('score').textContent,1);target().click();assert.equal(el('score').textContent,2);assert.equal(el('best').textContent,2);
trap().click();assert.equal(el('score').textContent,1);
doc.events.keydown({key:String(cells.indexOf(target())+1)});assert.equal(el('score').textContent,2);
el('lang').click();assert.equal(el('title').textContent,'訊號切換');el('lang').click();assert.equal(el('title').textContent,'Signal Switch');
now=5000;frameFunc(now);assert.equal(el('feedback').textContent,'Miss! Streak reset.');
now=15000;frameFunc(now);assert.equal(el('time').textContent,'0.0');assert.equal(el('start').textContent,'PLAY AGAIN');assert.equal(target(),undefined);
el('start').click();assert.equal(el('score').textContent,0);assert.equal(el('best').textContent,0);assert.ok(target());assert.ok(trap());console.log('PASS: 9 tiles, hit, streak, trap, keyboard, bilingual toggle, timeout/miss, round expiry, replay (simulated DOM/time)');
