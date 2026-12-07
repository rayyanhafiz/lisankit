import test from 'node:test';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {strip,normalize,tokenize,frequency,csv} from '../docs/core.mjs';
test('diacritics',()=>assert.equal(strip('كِتَابٌ'),'كتاب'));
test('canonical hamza',()=>assert.equal(strip('ا\u0654'),'أ'));
test('normalize',()=>assert.equal(normalize('إِنْسَان'),'انسان'));
test('preserve alef',()=>assert.equal(normalize('أَحْمَد',false),'أحمد'));
test('digits and punctuation',()=>assert.deepEqual(tokenize('كتاب١٢قلم، abc'),['كتاب','قلم']));
test('tatweel',()=>assert.deepEqual(tokenize('كـتاب'),['كتاب']));
test('frequency',()=>assert.deepEqual(frequency('كتاب قلم كتاب'),[['كتاب',2],['قلم',1]]));
test('empty',()=>assert.deepEqual(tokenize(''),[]));
test('CSV UTF-8 BOM',()=>assert.equal(csv('كتاب كتاب'),'\uFEFFword,count\r\n"كتاب",2'));
test('Arabic small waw',()=>{
  const fixture = new URL('./fixtures/small-waw.json', import.meta.url);
  const example = JSON.parse(readFileSync(fixture, 'utf8'));
  assert.deepEqual(tokenize(example.input), example.browser);
});
