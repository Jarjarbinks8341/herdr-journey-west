import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { Player, TRACKS, VOLUMES, musicFor, ownTrack } from "../mods/pilgrims-status/music.js";

const root = new URL("../", import.meta.url);
const settle = () => new Promise(resolve => setImmediate(resolve));
const soft = musicFor({ music: "soft" });
const normal = musicFor({ music: "normal" });

function fake(tracks = TRACKS) {
  let time = 0;
  const state = { files: "", plays: [], kills: [], open: [] };
  async function exec(cmd, args) {
    if (cmd === "ls") {
      assert.deepEqual(args, ["/h/.config/music/journey-west"]);
      return { code: state.files ? 0 : 1, stdout: state.files };
    }
    if (cmd === "pkill") {
      state.kills.push(args);
      return { code: 0 };
    }
    assert.equal(cmd, "afplay");
    state.plays.push(args);
    return new Promise(resolve => state.open.push(resolve));
  }
  state.player = new Player({ exec, home: "/h/.config", now: () => time, tracks });
  state.finish = async (ms = 90000, code = 0) => {
    time += ms;
    state.open.shift()({ code });
    await settle();
  };
  return state;
}

test("music defaults to off, respects pause and requires macOS", () => {
  const { music } = JSON.parse(readFileSync(new URL("layouts/journey-west.json", root))).options;
  assert.equal(music.default, "off");
  assert.deepEqual(music.choices.map(c => c.value), ["off", ...Object.keys(VOLUMES)]);
  for (const value of [undefined, "off", "other"]) assert.equal(musicFor({ music: value }), null);
  for (const platform of ["linux", "windows", ""]) assert.equal(musicFor({ music: "soft" }, { platform }), null);
  assert.equal(musicFor({ music: "normal" }, { paused: true }), null);
  assert.deepEqual(soft, { volume: 0.15 });
  assert.deepEqual(normal, { volume: 0.4 });
  const dir = new URL("mods/pilgrims-status/music/", root);
  assert.deepEqual(readdirSync(dir), TRACKS.map(track => track + ".m4a"));
  const audio = readFileSync(new URL("bashiyi.m4a", dir));
  assert.ok(audio.length > 100000);
  assert.equal(audio.toString("ascii",4,8), "ftyp");
});

test("repeated renders do not restart a track and the next round checks for overrides", async () => {
  const f = fake();
  f.player.want(soft);
  await settle();
  await f.player.want({ ...soft });
  const play = ["-v", "0.15", "/h/.config/mods/pilgrims-status/music/bashiyi.m4a"];
  assert.deepEqual(f.plays, [play]);
  await f.finish();
  assert.deepEqual(f.plays, [play, play]);
  f.files = "local track.wav\nall.mp3\nBashiyi.FLAC\n";
  await f.finish();
  assert.equal(f.plays.at(-1)[2], "/h/.config/music/journey-west/Bashiyi.FLAC");
  assert.equal(ownTrack(["local track.wav", "all.mp3"], "bashiyi"), "all.mp3");
  assert.equal(ownTrack(["local track.wav"], "bashiyi"), "local track.wav");
  assert.equal(ownTrack(["skip.txt"], "bashiyi"), null);
  await f.player.stop();
  await f.finish();
  assert.equal(f.plays.length, 3);
});

test("volume changes and pause cancel the previous loop without touching another theme", async () => {
  const f = fake();
  f.player.want(soft);
  await settle();
  f.player.want(normal);
  await settle();
  await f.finish(9000, 15);
  await f.player.want(null);
  await f.finish(9000, 15);
  assert.deepEqual(f.plays.map(p => p[1]), ["0.15", "0.4"]);
  assert.equal(f.kills.length, 3);
  for (const [flag, pattern] of f.kills) {
    assert.equal(flag, "-f");
    const re = new RegExp(pattern);
    for (const folder of ["mods/pilgrims-status/music", "music/journey-west"])
      assert.match("afplay -v 0.15 /h/.config/" + folder + "/song.wav", re);
    for (const folder of ["mods/sanguo-status/music", "music/three-kingdoms", "music/journey-west-copy"])
      assert.doesNotMatch("afplay -v 0.15 /h/.config/" + folder + "/song.wav", re);
  }
});

test("a playlist rotates across pauses and stop cancels pending starts", async () => {
  const f = fake(["one", "two"]);
  f.player.want(soft);
  await f.player.stop();
  await settle();
  assert.equal(f.plays.length, 0);
  f.player.want(soft);
  await settle();
  await f.player.want(null);
  await f.finish();
  f.player.want(soft);
  await settle();
  await f.finish();
  assert.deepEqual(f.plays.map(p => p[2].split("/").pop()), ["one.m4a", "two.m4a", "one.m4a"]);
});

test("three short failures stop the loop", async t => {
  t.mock.method(console, "error", () => {});
  const f = fake();
  f.player.want(normal);
  await settle();
  for (let n = 0; n < 3; n++) await f.finish(10, 1);
  assert.equal(f.plays.length, 3);
  assert.equal(console.error.mock.callCount(), 1);
});
