// Who plays whom. The manager is Tang Sanzang, everyone he sends out is a disciple.

export const MANAGER = "tangseng";
export const DISCIPLES = ["wukong", "bajie", "wujing", "bailongma", "nezha", "erlang"];
// Join the casting only for agents started while the system is dark.
export const NIGHT_DEMONS = ["niumowang", "tieshan"];
// `hc label <terminal> west.role=nezha` picks a character by hand.
export const ROLE_LABEL = "west.role";

export const HEROES = [MANAGER, ...DISCIPLES, ...NIGHT_DEMONS];
export const RARE_CHANCE = 0.1;
export const MACAQUE_CHANCE = 0.01;

// A random pick among the least-cast characters: everyone gets a turn before anyone repeats.
export function pickHero(pool, heroes, random = Math.random) {
  const uses = (hero) => heroes.filter((h) => h === hero).length;
  const fewest = Math.min(...pool.map(uses));
  const choices = pool.filter((hero) => uses(hero) === fewest);
  return choices[Math.floor(random() * choices.length)];
}

// The edition a fresh casting draws: "macaque" (Wukong only, tried first), "rare", or null.
export function drawEdition(hero, random = Math.random) {
  if (hero === "wukong" && random() < MACAQUE_CHANCE) return "macaque";
  return random() < RARE_CHANCE ? "rare" : null;
}

// players: [{ address, parent, claude, role }], parent being another player's address or null.
// Each keeps the character it got first. The one manager is an agent nobody started: a Claude,
// or whoever has helpers. Returns new { cast, rare, changed }.
export function castPlayers(players, stored, storedRare, { alive = null, dark = false, random = Math.random } = {}) {
  const cast = { ...stored };
  const rare = { ...storedRare };
  let changed = false;
  const assign = (address, hero) => {
    cast[address] = hero;
    delete rare[address];
    const edition = drawEdition(hero, random);
    if (edition) rare[address] = { sprite: `${hero}-${edition}` };
    changed = true;
  };
  if (alive) {
    for (const book of [cast, rare]) {
      for (const address of Object.keys(book)) if (!alive.has(address)) { delete book[address]; changed = true; }
    }
  }
  for (const p of players) if (HEROES.includes(p.role) && cast[p.address] !== p.role) assign(p.address, p.role);

  const free = players.filter((p) => !HEROES.includes(p.role));
  const leads = (p) => players.some((k) => k.parent === p.address);
  if (!Object.values(cast).includes(MANAGER)) {
    const manager = free.find((p) => !p.parent && leads(p)) ?? free.find((p) => !p.parent && p.claude && !cast[p.address]);
    if (manager) assign(manager.address, MANAGER);
  }
  const pool = dark ? [...DISCIPLES, ...NIGHT_DEMONS] : DISCIPLES;
  for (const p of free) {
    if (HEROES.includes(cast[p.address])) continue;
    assign(p.address, pickHero(pool, players.map((q) => cast[q.address]).filter(Boolean), random));
  }
  return { cast, rare, changed };
}
