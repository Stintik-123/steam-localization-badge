const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const src = fs.readFileSync('millennium-plugin/.millennium/Dist/index.js', 'utf8');
const start = src.indexOf('  function translateAchievementsInDoc(');
const end = src.indexOf('  function findLiveWindowForDoc(', start);
const fn = src.slice(start, end);

test('achievement translation preserves the text node React may insert before', () => {
  const text = {nodeType:3, nodeValue:'Unlocked'};
  const attrs = new Map();
  const element = {childNodes:[text], get textContent() { return this.childNodes.map(n => n.nodeValue).join(''); }, set textContent(value) { this.childNodes = [{nodeType:3,nodeValue:value}]; }, getAttribute: name => attrs.get(name), setAttribute: (name,value) => attrs.set(name,value)};
  const doc = {querySelectorAll: () => [element], createTreeWalker: el => { let i = -1; return {currentNode:null, nextNode() { i++; this.currentNode = el.childNodes[i]; return i < el.childNodes.length; }}; }};
  const ctx = {window:{}, settings:{enableLbk:true}, resolveTargetLang:() => ({code:'uk'}), lbkState:{achievements:{apps:{'1':{'Unlocked':'Відкрито'}}}}, ACH_ATTR:'translated'};
  vm.runInNewContext(`${fn}\ntranslateAchievementsInDoc`, ctx)(doc, '1');
  assert.strictEqual(element.childNodes[0], text);
  assert.equal(text.nodeValue, 'Відкрито');
  assert.equal(attrs.get('translated'), '1');
});

test('achievement text split across multiple nodes is left unchanged', () => {
  const nodes = [{nodeValue:'Un'}, {nodeValue:'locked'}];
  const element = {childNodes:nodes, get textContent() {return nodes.map(n => n.nodeValue).join('');}, getAttribute:()=>null, setAttribute:()=>assert.fail('must not mark untranslated content')};
  const doc = {querySelectorAll:()=>[element],createTreeWalker:()=>{let i=-1;return {currentNode:null,nextNode(){this.currentNode=nodes[++i];return i<nodes.length;}};}};
  const ctx = {window:{},settings:{enableLbk:true},resolveTargetLang:()=>({code:'uk'}),lbkState:{achievements:{apps:{'1':{'Unlocked':'Відкрито'}}}},ACH_ATTR:'translated'};
  vm.runInNewContext(`${fn}\ntranslateAchievementsInDoc`, ctx)(doc,'1');
  assert.deepEqual(nodes.map(n=>n.nodeValue), ['Un','locked']);
});

test('the fallback does not alter achievements while LBK Bridge is active', () => {
  const doc = {querySelectorAll: () => assert.fail('LBK Bridge takes precedence')};
  const ctx = {window:{__LBK_BRIDGE__:{}},settings:{enableLbk:true},resolveTargetLang:()=>({code:'uk'}),lbkState:{achievements:{apps:{'1':{'Unlocked':'Відкрито'}}}},ACH_ATTR:'translated'};
  vm.runInNewContext(`${fn}\ntranslateAchievementsInDoc`, ctx)(doc,'1');
});
