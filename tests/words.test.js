// Run with: node --test tests/*.test.js
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { WORDS, wordsFor, parseLanguage, displayName } from "../mods/pilgrims/words.js";
import { HEROES } from "../mods/pilgrims/casting.js";

const shape = (v) => (v && typeof v === "object" ? Object.fromEntries(Object.keys(v).sort().map((k) => [k, shape(v[k])])) : typeof v);

test("both languages have every word", () => {
  assert.deepEqual(shape(WORDS.en), shape(WORDS.zh));
  for (const words of Object.values(WORDS)) {
    for (const hero of HEROES) {
      assert.ok(words.names[hero] && words.editions.rare[hero], hero);
      for (const line of Object.values(words.lines[hero])) assert.ok(line.includes("{name}"), line);
    }
  }
  assert.doesNotMatch(JSON.stringify(WORDS.en), /[\u4e00-\u9fff]/);
});

test("the person's choice wins, then the system, then Chinese", () => {
  assert.equal(wordsFor("en", "zh"), WORDS.en);
  assert.equal(wordsFor("zh", "en"), WORDS.zh);
  assert.equal(wordsFor("auto", "en"), WORDS.en);
  assert.equal(wordsFor(undefined, undefined), WORDS.zh);
});

test("reads the system's first language", () => {
  assert.equal(parseLanguage('(\n    "zh-Hans-AU",\n    "en-AU"\n)'), "zh");
  assert.equal(parseLanguage('(\n    "en-US",\n    "zh-Hans-US"\n)'), "en");
  assert.equal(parseLanguage("zh_CN.UTF-8\n"), "zh");
  assert.equal(parseLanguage("ja_JP.UTF-8"), "en");
  assert.equal(parseLanguage("\n"), null);
});

test("an edition has its own name", () => {
  assert.equal(displayName(WORDS.en, "wukong", { sprite: "wukong-macaque" }), "Six-Eared Macaque");
  assert.equal(displayName(WORDS.zh, "wukong", { name: "old", sprite: "wukong-rare" }), "斗战胜佛");
  assert.equal(displayName(WORDS.en, "nezha", null), "Nezha");
  assert.equal(displayName(WORDS.en, undefined, undefined), "");
});

test("the mods and the option hold no words of their own", () => {
  const english = Object.values(WORDS.en.ui).filter((word) => typeof word === "string");
  for (const mod of ["pilgrims", "pilgrims-toast", "pilgrims-status", "west-realms"]) {
    const source = readFileSync(new URL(`../mods/${mod}/main.js`, import.meta.url), "utf8");
    assert.doesNotMatch(source, /[\u4e00-\u9fff]/, mod);
    for (const word of english) assert.ok(!source.includes(`"${word}"`), `${mod}: "${word}" belongs in words.js`);
  }
  const { language } = JSON.parse(readFileSync(new URL("../layouts/journey-west.json", import.meta.url), "utf8")).options;
  assert.deepEqual(language.choices.map((c) => c.value), ["auto", ...Object.keys(WORDS)]);
});

test("the copies of words.js are the same", () => {
  const read = (mod) => readFileSync(new URL(`../mods/${mod}/words.js`, import.meta.url), "utf8");
  assert.equal(read("pilgrims-toast"), read("pilgrims"));
  assert.equal(read("pilgrims-status"), read("pilgrims"));
  assert.equal(read("west-realms"), read("pilgrims"));
});
