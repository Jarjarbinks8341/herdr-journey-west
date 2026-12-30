// Run with: node --test tests/*.test.js
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { pickHero, drawEdition, castPlayers, DISCIPLES, HEROES } from "../mods/pilgrims/casting.js";

const NEVER = () => 0.999; // no edition, last of the pool
const player = (address, extra = {}) => ({ address, parent: null, claude: false, role: null, ...extra });
const cast = (players, stored = {}, options = {}) => castPlayers(players, stored, {}, { random: NEVER, ...options });

test("never repeats a disciple while one is free", () => {
  assert.equal(pickHero(DISCIPLES, DISCIPLES.slice(1)), DISCIPLES[0]);
  assert.equal(pickHero(DISCIPLES, [...DISCIPLES, "wukong"], () => 0), "bajie");
});

test("editions", () => {
  const rolls = (...v) => () => v.shift();
  assert.equal(drawEdition("wukong", rolls(0.009)), "macaque");
  assert.equal(drawEdition("wukong", rolls(0.01, 0.099)), "rare");
  assert.equal(drawEdition("bajie", rolls(0.1)), null);
});

test("Claude leads and the workers it starts are disciples", () => {
  const { cast: c } = cast([player("t3", { claude: true }), player("mini/t14", { parent: "t3" }), player("t5", { parent: "t3", claude: true })]);
  assert.equal(c.t3, "tangseng");
  assert.ok(DISCIPLES.includes(c["mini/t14"]) && DISCIPLES.includes(c.t5));
  assert.notEqual(c["mini/t14"], c.t5);
});

test("there is one manager: a second Claude is a disciple", () => {
  const { cast: c } = cast([player("t1", { claude: true }), player("t2", { claude: true })]);
  assert.deepEqual(Object.values(c).filter((h) => h === "tangseng").length, 1);
});

test("a lone worker is never the manager", () => {
  assert.notEqual(cast([player("t1")]).cast.t1, "tangseng");
});

test("whoever has helpers is preferred, and promoted when there is no manager", () => {
  const players = [player("t1", { claude: true }), player("t2"), player("t3", { parent: "t2" })];
  assert.equal(cast(players).cast.t2, "tangseng");
  assert.equal(cast(players.slice(1), { t2: "bajie", t3: "wukong" }).cast.t2, "tangseng");
});

test("everyone keeps their character, the closed ones give theirs back", () => {
  const stored = { t1: "tangseng", t2: "nezha", t9: "wukong" };
  const r = cast([player("t1", { claude: true }), player("t2", { parent: "t1" })], stored, { alive: new Set(["t1", "t2"]) });
  assert.deepEqual(r.cast, { t1: "tangseng", t2: "nezha" });
  assert.equal(cast([player("t1", { claude: true }), player("t2", { parent: "t1" })], r.cast).changed, false);
});

test("a label picks the character", () => {
  assert.equal(cast([player("t1", { role: "bajie" })], { t1: "nezha" }).cast.t1, "bajie");
  assert.ok(HEROES.includes(cast([player("t1", { role: "nobody" })]).cast.t1));
});

test("the Bull Demon King and Princess Iron Fan only enter random draws at night", () => {
  const all = Array.from({ length: 12 }, (_, i) => player(`t${i}`));
  const day = Object.values(cast(all).cast);
  const night = Object.values(cast(all, {}, { dark: true }).cast);
  for (const hero of ["niumowang", "tieshan"]) {
    assert.ok(!day.includes(hero));
    assert.ok(night.includes(hero));
  }
});

test("a label picks Princess Iron Fan in either mode", () => {
  for (const dark of [false, true]) {
    assert.equal(cast([player("t1", { role: "tieshan" })], {}, { dark }).cast.t1, "tieshan");
  }
});

test("every character and edition has its art in every state", () => {
  const bases = [...HEROES, ...HEROES.map((h) => `${h}-rare`), "wukong-macaque"];
  for (const b of bases) {
    for (const pose of ["", "-work", "-2", "-idle", "-idle-2", "-blocked", "-done"]) {
      assert.ok(existsSync(new URL(`../mods/pilgrims/sprites/${b}${pose}.svg`, import.meta.url)), b + pose);
    }
    for (const pose of ["-blocked", "-done"]) assert.ok(existsSync(new URL(`../mods/pilgrims/banners/${b}${pose}.png`, import.meta.url)), b + pose);
  }
});
