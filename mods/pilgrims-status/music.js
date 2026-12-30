// Background music through macOS's afplay. Herdr's own playSound can't be stopped, so it won't do.
// Elsewhere there is no player to count on, and the music stays silent.

const FOLDER = "mods/pilgrims-status/music";
const OWN_FOLDER = "music/journey-west";
const OWN_FILE = /\.(mp3|m4a|aac|wav|aiff?|flac)$/i;
export const TRACKS = ["bashiyi"];
export const VOLUMES = { soft: 0.15, normal: 0.4 };
// A track lasts a minute or more. One that ends sooner than this was killed or couldn't play.
const TOO_SHORT = 5000;
const MAX_FAILURES = 3;
const EXEC_TIMEOUT = 600000;

export function musicFor({ music }, { paused = false, platform = "macos" } = {}) {
  if (paused || platform !== "macos" || !Object.hasOwn(VOLUMES, music ?? "")) return null;
  return { volume: VOLUMES[music] };
}

// Prefer a named replacement, then all.*, then any other playable file.
export function ownTrack(names, track) {
  const files = names.filter(name => OWN_FILE.test(name)).sort();
  const called = wanted => files.find(name => name.replace(OWN_FILE, "").toLowerCase() === wanted);
  return called(track) ?? called("all") ?? files[0] ?? null;
}

export class Player {
  constructor({ exec, home, now = Date.now, tracks = TRACKS }) {
    this.exec = exec;
    this.folder = `${home}/${FOLDER}`;
    this.ownFolder = `${home}/${OWN_FOLDER}`;
    this.now = now;
    this.key = null;
    this.turn = 0;
    this.tracks = tracks;
    this.round = 0;
  }

  // Safe to call on every render: only a change does anything.
  async want(next) {
    const key = next?.volume ?? null;
    if (key === this.key) return;
    this.key = key;
    const turn = ++this.turn;
    await this.kill();
    let failures = 0;
    while (next && turn === this.turn) {
      const file = await this.fileFor(this.tracks[this.round % this.tracks.length]);
      if (turn !== this.turn) return;
      this.round++;
      const started = this.now();
      let problem;
      try {
        const { code, stderr } = await this.exec("afplay", ["-v", String(next.volume), file], { timeout: EXEC_TIMEOUT });
        problem = `afplay exited with ${code} ${stderr ?? ""}`.trim();
      } catch (e) {
        // Out of time on a very long file: end it, or the next round would play over it.
        if (turn !== this.turn) return;
        problem = String(e?.message ?? e);
        await this.kill();
      }
      failures = this.now() - started < TOO_SHORT ? failures + 1 : 0;
      if (failures < MAX_FAILURES || turn !== this.turn) continue;
      console.error(`Background music stopped: ${problem}`);
      return;
    }
  }

  // Looked up before every round, so a file dropped in is picked up at the next one.
  async fileFor(track) {
    let own = null;
    try {
      const { code, stdout } = await this.exec("ls", [this.ownFolder]);
      if (code === 0) own = ownTrack(stdout.split("\n"), track);
    } catch (e) {
      console.warn(`Background music: can't list ${this.ownFolder}: ${e?.message ?? e}`);
    }
    if (own) return `${this.ownFolder}/${own}`;
    return `${this.folder}/${track}.m4a`;
  }

  stop() {
    this.key = null;
    this.turn++;
    return this.kill();
  }

  // By path, not by process id: it also ends a track left over from a crash or a mod reload.
  async kill() {
    const [ours, own] = [this.folder, this.ownFolder].map((path) => path.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    try {
      await this.exec("pkill", ["-f", `afplay -v [0-9.]+ (${ours}|${own})/`]);
    } catch (e) {
      console.warn(`Background music: pkill failed: ${e?.message ?? e}`);
    }
  }
}
