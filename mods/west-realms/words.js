// Every word this layout shows, in Chinese and English. A mod can't import another's
// files, so pilgrims-toast, pilgrims-status and west-realms hold copies: edit this one, then copy it over them.

// The layout option: "auto", "zh" or "en".
export const LANGUAGE_OPTION = "language";
// Shared key: "zh" or "en", as the pilgrims mod read it off the system.
export const SYSTEM_LANGUAGE_KEY = "west.system_language";

const zh = {
  names: {
    tangseng: "唐僧", wukong: "悟空", bajie: "八戒", wujing: "沙僧",
    bailongma: "白龙马", nezha: "哪吒", erlang: "二郎神", niumowang: "牛魔王",
    tieshan: "铁扇公主",
  },
  editions: {
    rare: {
      tangseng: "旃檀功德佛", wukong: "斗战胜佛", bajie: "净坛使者", wujing: "金身罗汉",
      bailongma: "八部天龙马", nezha: "莲花化身哪吒", erlang: "显圣真君", niumowang: "平天大圣",
      tieshan: "铁扇仙",
    },
    macaque: { wukong: "六耳猕猴" },
  },
  master: "师父",
  // The status word on a line of its own, for names too long to share theirs.
  moodBelow: false,
  mood: { working: "取经路上", idle: "打坐歇息", done: "取回真经", blocked: "求佛祖示下" },
  masterMood: { working: "调度徒弟", idle: "诵经打坐", done: "功德圆满", blocked: "求佛祖示下" },
  // After 10, 30 and 60 minutes of work.
  road: ["翻山越岭", "深入妖洞", "九九八十一难"],
  agents: "取经队伍",
  noAgents: "还没有人上路。agent 报告状态后会出现在这里。",
  section: { blocked: "等你定夺", done: "已完成", working: "进行中", idle: "空闲" },
  sort: "排序",
  sortBy: (label) => `排序：${label}`,
  sorts: { priority: "按轻重缓急", grouped: "按空间分组" },
  pinned: "置顶", pin: "置顶", unpin: "取消置顶",
  count: {
    blocked: (n) => `${n} 位等你定夺`, done: (n) => `${n} 位已取经`,
    working: (n) => `${n} 位在路上`, idle: (n) => `${n} 位在打坐`,
  },
  nobody: "路上无人",
  // Everything around the pilgrims: spaces, machines, the status bar and login notices.
  ui: {
    musicPause: "暂停音乐", musicPlay: "播放音乐",
    spaces: "空间", thisComputer: "本机", commands: "命令", loading: "加载中…",
    copy: "复制", copied: "已复制",
    needsLogin: "需要登录，请运行",
    machineNeedsLogin: (machine) => `${machine} 需要登录，请运行`,
    loginTip: (machine, command) => `${machine} 需要登录：运行 ${command}。点击可复制。`,
    machineState: { connected: "已连接", connecting: "连接中", asleep: "休眠", unreachable: "无法连接", needs_login: "需要登录" },
    stopsOnLogout: "断开连接后 agent 会停止。点击查看解决办法。",
    rebuilt: "已重建 ·", rebuiltTip: "这台机器已重建或更换。点击连接新机器。",
    connect: "连接", connecting: "连接中…", connectFailed: "无法连接。",
    newSpaceOn: (machine) => `在${machine ?? "本机"}新建空间`, newSpaceThere: "在此新建空间",
    usageWeek: "每周",
    usage: (period, percent, resets) => `${period} 已用 ${percent}%${resets ? `，${resets} 重置` : ""}`,
  },
  // {name} is the display name, so an edition reuses its hero's lines.
  lines: {
    tangseng: { done: "{name}：善哉善哉，功德圆满", blocked: "{name}：弟子愚钝，请佛祖示下" },
    wukong: { done: "{name}：俺老孙回来也！", blocked: "{name}：快说，这妖怪打不打？" },
    bajie: { done: "{name}：活干完了，可以开饭了吧？", blocked: "{name}：要不……咱们先散伙？" },
    wujing: { done: "{name}：大师兄，经书都挑回来了", blocked: "{name}：师父被抓走了，你快拿个主意" },
    bailongma: { done: "{name} 驮着经书回来了", blocked: "{name} 停在岔路口，等你指路" },
    nezha: { done: "{name}：小爷我搞定了！", blocked: "{name}：我命由我，但这一步得问你" },
    erlang: { done: "{name}：天眼看过，没有破绽", blocked: "{name}：听调不听宣，这次等你发话" },
    niumowang: { done: "{name}：俺老牛办妥了", blocked: "{name}：芭蕉扇借不借？你说了算" },
    tieshan: { done: "{name}：一扇下去，火灭了", blocked: "{name}：想借扇子？先给我个准话" },
  },
};

const en = {
  names: {
    tangseng: "Tang Sanzang", wukong: "Sun Wukong", bajie: "Zhu Bajie", wujing: "Sha Wujing",
    bailongma: "White Dragon Horse", nezha: "Nezha", erlang: "Erlang Shen", niumowang: "Bull Demon King",
    tieshan: "Princess Iron Fan",
  },
  editions: {
    rare: {
      tangseng: "Buddha of Sandalwood", wukong: "Victorious Fighting Buddha", bajie: "Cleaner of Altars", wujing: "Golden Arhat",
      bailongma: "Heavenly Dragon Horse", nezha: "Lotus-born Nezha", erlang: "True Lord Erlang", niumowang: "Heaven-leveling Sage",
      tieshan: "Iron Fan Immortal",
    },
    macaque: { wukong: "Six-Eared Macaque" },
  },
  master: "Master",
  moodBelow: true,
  mood: { working: "On the road", idle: "Meditating", done: "Scripture won", blocked: "Asks the Buddha" },
  masterMood: { working: "Directing", idle: "Chanting", done: "Enlightened", blocked: "Asks the Buddha" },
  road: ["Over the mountains", "In the demon's cave", "81 Tribulations"],
  agents: "Pilgrims",
  noAgents: "Nobody is on the road yet. Agents show up here when they report their status.",
  section: { blocked: "Needs you", done: "Done", working: "Working", idle: "Idle" },
  sort: "Sort agents",
  sortBy: (label) => `Sort agents: ${label}`,
  sorts: { priority: "Priority", grouped: "Grouped by space" },
  pinned: "Pinned", pin: "Pin to the top", unpin: "Unpin",
  count: {
    blocked: (n) => `${n} asking the Buddha`, done: (n) => `${n} with scripture`,
    working: (n) => `${n} on the road`, idle: (n) => `${n} meditating`,
  },
  nobody: "The road is quiet",
  ui: {
    musicPause: "Pause the music", musicPlay: "Play the music",
    spaces: "Spaces", thisComputer: "This computer", commands: "commands", loading: "Loading…",
    copy: "Copy", copied: "Copied",
    needsLogin: "needs a login: run",
    machineNeedsLogin: (machine) => `${machine} needs a login: run`,
    loginTip: (machine, command) => `${machine} needs a login: run ${command}. Click for Copy.`,
    machineState: { connected: "connected", connecting: "connecting", asleep: "asleep", unreachable: "unreachable", needs_login: "needs login" },
    stopsOnLogout: "Agents stop when you disconnect. Click for the fix.",
    rebuilt: "rebuilt ·", rebuiltTip: "This machine was rebuilt or replaced. Click to connect to the new one.",
    connect: "Connect", connecting: "Connecting…", connectFailed: "Couldn't connect.",
    newSpaceOn: (machine) => `New space on ${machine ?? "this computer"}`, newSpaceThere: "New space there",
    usageWeek: "week",
    usage: (period, percent, resets) => `${period} ${percent}% used${resets ? `, resets ${resets}` : ""}`,
  },
  lines: {
    tangseng: { done: "{name}: Amitabha. It is accomplished", blocked: "{name} humbly asks the Buddha: you" },
    wukong: { done: "{name}: Old Sun is back!", blocked: "{name}: Quick, do I hit this demon or not?" },
    bajie: { done: "{name}: All done. Is it lunch yet?", blocked: "{name}: Shall we just split the luggage and go home?" },
    wujing: { done: "{name} carried every scripture home", blocked: "{name}: Master's been captured! What now?" },
    bailongma: { done: "{name} is back with the scriptures", blocked: "{name} waits at the crossroads for you" },
    nezha: { done: "{name}: Nailed it!", blocked: "{name}: My fate is mine, but this step is yours" },
    erlang: { done: "{name}: My third eye sees no flaw", blocked: "{name} takes no summons, but awaits your word" },
    niumowang: { done: "{name}: The Bull has handled it", blocked: "{name}: Lend the Banana Fan? You decide" },
    tieshan: { done: "{name}: One wave, and the fire is out", blocked: "{name}: Want the fan? Give me an answer first" },
  },
};

export const WORDS = { zh, en };

// The person's choice, else the system's language, else Chinese.
export const wordsFor = (choice, system) => WORDS[choice] ?? WORDS[system] ?? zh;

// `defaults read -g AppleLanguages` or a POSIX locale to "zh", "en", or null when it says nothing.
// Only the first language counts; any that isn't Chinese reads English.
export function parseLanguage(text) {
  const first = /[A-Za-z]+/.exec(text ?? "")?.[0].toLowerCase();
  if (!first) return null;
  return first === "zh" ? "zh" : "en";
}

// `edition` is { sprite: "wukong-rare" }, or nothing.
export function displayName(words, hero, edition) {
  const kind = edition?.sprite?.split("-")[1];
  return words.editions[kind]?.[hero] ?? words.names[hero] ?? hero ?? "";
}
