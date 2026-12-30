# Journey to the West · 西游记

Your lead agent is Tang Sanzang and the workers it starts are his disciples: animated pixel portraits of Wukong, Bajie, Wujing, the White Dragon Horse in human form, Nezha and Erlang. The portraits show a yellow arrow while working, closed eyes while idle and a green check when done. Dunhuang by day, the Flaming Mountains by night, when the Bull Demon King and Princess Iron Fan join the cast. The interface speaks English or Chinese.

![Journey to the West](preview.png)

![By day, in Chinese](docs/day-zh.png)

Adapted from [Middle-earth](https://github.com/joaovitorwoliveira/herdr-middle-earth) by joaovitorwoliveira (MIT).

## What you see

The window is a row with no system title bar (`"titlebar": "none"`); the macOS window buttons sit at `[12, 16]`. Ui font `.SystemUIFont`, terminal padding `[14, 12]`. The root's background is a 2400x1400 PNG with `"fit": "cover"`: a pixel-art scene on a 300x175 grid, 8x, with Wujing, Bajie, Tang Sanzang on the horse and Wukong walking right along the lower right. By night they pass burning mountains under a grey battle station where the moon should be; by day, dunes, misty green mountains, a pagoda and a pale sun. The option `backdrop` swaps it for a halftone glow from the bottom-right corner. Pane cards are transparent (`#00000000`) and `terminal_opacity` is 0.5, so the backdrop shows through the terminals. A 1px `border` divider runs between the columns.

- **Sidebar, left, 268px** (min 44, max 480, not resizable), on `chrome`:
  - **Brand**, 46px: the shipped `workspace-chrome`; a window drag area.
  - **Spaces** (`west-realms`), weight 1, min 90: each space has a 20px pixel emblem. Seven in order: 花果山 (peach), 天宫 (palace), 龙宫 (trident), 五行山 (rock hand), 火焰山 (fire), 盘丝洞 (web), 灵山 (lotus).
  - **Agents** (`pilgrims`, titled Pilgrims or 取经队伍), weight 1, min 90: each card has a 36px portrait beside the character's name in semibold, a status word in `dim`, the model, the space, the tab title and the context bar. The manager carries a small `accent` chip, Master or 师父. In English the chip and the status word sit on a line of their own under the name, because the names are longer; in Chinese they share the name's line. Helpers hang under their parent as rows with a 36px portrait, "悟空 · <task name>", the machine's name when it runs on another one, and its status.
  - **Footer**, 69px: `workspace-chrome` with `{ "footer": true }`.
- **Work column**, right:
  - **Tabs**, 42px: the shipped `tabs`; a window drag area.
  - **Body**: a row with padding 8 and gap 8. Panes are cards: radius 10, a 1px `border` that turns `accent` on focus, a 30px `pane` header always shown. A Files/Changes stack (368px, min 280, max 900) starts hidden on the right.
  - **Status bar**, 36px (`pilgrims-status`): the machine, the branch, a colored dot and count per state ("N asking the Buddha", "N with scripture", "N on the road", "N meditating", or "The road is quiet"), then the Claude, Codex and Gemini limits used, and the palette hint.

Themes, set on the layout as `{ "light": "west-day", "dark": "west-night" }`:

- **west-day**: background `#f7eeda`, text `#3a2a22`, accent `#a8322a`, chrome `#ecdcb8`, canvas `#f0e4c8`, popover `#fcf6e6`, border `#d6bd8c`, input `#b08a50`, hover `#e4d0a2`, selected `#f0cfa8`, muted `#64503c`, dim `#846c50`.
- **west-night**: background `#10111c`, text `#e8dcc4`, accent `#f0a030`, chrome `#171827`, canvas `#131421`, popover `#1c1d2e`, border `#33324c`, input `#6a5a3a`, hover `#22233a`, selected `#2c2940`, muted `#c6bca8`, dim `#978d88`.

## How it behaves

- **Language.** The layout option `language` (Settings > Look) is `auto`, `zh` or `en`, `auto` by default. `auto` follows the system's first language: Chinese reads Chinese, anything else English, and Chinese when it can't be read (Windows). A change shows at once. The Chinese words quoted below have English counterparts in `words.js`: 取经路上 is On the road, 翻山越岭 Over the mountains, 深入妖洞 In the demon's cave, 九九八十一难 81 Tribulations, 打坐歇息 Meditating, 取回真经 Scripture won, 求佛祖示下 Asks the Buddha.
- **The manager.** At most one agent is cast as Tang Sanzang (a label can add another). An agent nobody started that has helpers comes first; otherwise a newly seen Claude Code that nobody started. When the manager closes, an agent with helpers is promoted, or the next new Claude takes the part.
- **The disciples.** Everyone else draws a random least-used character from 悟空, 八戒, 沙僧, 白龙马, 哪吒 and 二郎神, so nobody repeats while one is free. 牛魔王 and 铁扇公主 enter the draw only in dark mode. Both can be selected by label in either mode.
- **By hand.** The terminal label `west.role=<hero>` picks a character: `hc run --bg --label west.role=nezha agy` or `hc label t7 west.role=bajie`. Heroes: `tangseng wukong bajie wujing bailongma nezha erlang niumowang tieshan`.
- The choice is kept per terminal address in shared `pilgrims.cast`, so it survives restarts.
- **Editions.** A new casting has a 10% chance of the enlightened edition (gold frame, its own name such as 斗战胜佛). Wukong first rolls 1% for 六耳猕猴, the Six-Eared Macaque. Kept in shared `pilgrims.rare` as `{ sprite }`; its name comes from `words.js`, so it follows the language.
- **Working:** the portrait lifts one pixel and the yellow arrow flashes on an 800ms loop. The status word follows the time worked: 取经路上, 翻山越岭 from 10 minutes, 深入妖洞 from 30, 九九八十一难 from 60. The manager says 调度徒弟.
- **Idle:** the character nods with eyes closed on an 1800ms loop. 打坐歇息, or 诵经打坐 for the manager.
- **Blocked:** a still portrait with an exclamation mark on red in the bottom-right corner. 求佛祖示下: the Buddha is you.
- **Done:** a still portrait with a check on green in the bottom-right corner. 取回真经, or 功德圆满 for the manager. Helper rows show a done helper as idle, as the shipped mod does.
- **Toasts** (`pilgrims-toast`): "<program> finished" and "<program> needs you" become the character's own line ("悟空：俺老孙回来也！", "八戒：要不……咱们先散伙？") with its 36px portrait. Other toasts look like Herdr's own.
- **System banners:** when the window is not active, the same text goes to macOS through `terminal-notifier` (falling back to `osascript`) or to Linux through `notify-send`, with the character's PNG.
- The number of blocked agents shows on the Dock icon. Clicks, keys, sorting and pinning are the shipped `agents` and `spaces` behavior.

## Built from

- **Layout:** a clone of `main` 0.1.16 (`layouts/journey-west.json`): root > `sidebar` (brand, `sidebar-lists` with `spaces` and `agents`, footer) and `work` (`tabs`, `work-body`, `status`). The four options are `language`, `backdrop`, `music` and `usage`. Usage is on by default.
- **Shipped mods used as they are:** `workspace-chrome`, `tabs`, `pane`, `files`, `changes`.
- **`pilgrims`:** a clone of `agents`. `words.js` holds every word in both languages, picked with `layoutOptions().language` and shared `west.system_language`, which this mod reads once with `defaults read -g AppleLanguages` on macOS and the POSIX locale variables elsewhere. `casting.js` is pure and holds the cast, the odds and `castPlayers()`. `castFor` in `main.js` feeds it `agents()` plus the live helpers in `terminals()`, using `parent`, `labels` and `program.key`. It runs `hc read` on Claude agents to find the model and context. `heroSprite` swaps two stacked `image()`s by looping their `opacity` between 7 and -6, which clamps to a crisp swap.
- **`pilgrims-status`:** a clone of `workspace-status`. While the window is visible and `usage` is on, it runs `claude -p /usage --safe-mode`, `codex app-server` and `agy usage --json` every 5 minutes. A provider that fails is hidden.
- **`pilgrims-toast`:** a clone of `toast`; reads `pilgrims.cast` and `pilgrims.rare`, runs the notifier named above.
- **`west-realms`:** a clone of `spaces`; keeps emblems in shared `west.emblems`, runs `git` and `hc machine ls` as the shipped mod does, and swaps the backdrop with `layout.set` when the appearance changes.
- **Music.** On macOS choose Soft or Normal in Settings > Look > Music (default Off). The ♪ button stores pause in `west.music.paused` in `shared.json`. The status mod loops `afplay` and stops it on layout change or window close. Files under `~/.config/herdr-app/music/journey-west/` take priority. *Eighty-One Trials* follows the departure from Chang’an, the western road, the demon’s cave, solitude under Five Elements Mountain and the approach to Spirit Mountain. Rebuild this original, sample-free synthesis with `uv run --no-project --with numpy --with scipy python tools/music.py` and ffmpeg.
- **Art.** The original 48×48 pixel portraits use traditional character designs and costume details from the TV series. No photographs appear in the art. With Pillow installed, run `python3 tools/portraits.py` to rebuild the SVGs, 192×192 notification PNGs, README galleries and layout preview. Append `sheet.png` for a contact sheet. `python3 tools/sprites.py` writes the 16×16 emblems. Its full-body figures still supply the backgrounds in `tools/scenes.py`. `tools/halftone.py` draws the glow.

## Watch out

- **A mod can't import another mod's files.** Herdr refuses `../pilgrims/words.js`, so `pilgrims-toast`, `pilgrims-status` and `west-realms` hold copies of `words.js`; a test keeps the four the same.
- **Installing takes more than `layouts/` and `mods/`.** Also copy `themes/west-day.json` and `themes/west-night.json` to the home's `themes/`, `backgrounds/journey-west/` to its `backgrounds/journey-west/`, and `layouts/journey-west.png` beside the layout. On macOS and Linux `./install.sh` does all of it and moves anything it replaces to `backups/journey-west-<time>/`. If the home has a `skillshare` mod, it also adds that panel to the installed layout.
- **`terminals()` is empty right after a start.** Pruning the cast then would recast everyone, so prune only when it has entries.
- **Helpers aren't in `agents()`.** They come from `terminals()` with a `parent`; only cast those whose program is an agent or reports a status.
- **Upgrading while the layout shows:** `layout.set` writes the whole layout from memory, so a backdrop change can overwrite a new layout file. Put the layout file in first, give Herdr two seconds to read it, then the mods. `install.sh` does this.
- **Quiet scenes:** the brightest 1% aside, text must keep 4.5:1 over the backdrop at `terminal_opacity`; the test checks both kinds.
- **Images load lazily:** the first frames after a switch show empty sprite slots.
- **Sprite size:** the SVGs declare 36×36 over a 48×48 viewBox, because Herdr rasterizes at the declared size.
- In Chinese, a long status word truncates beside the manager's chip at 268px.
- Tested on Herdr 0.1.21 and 0.1.23, macOS. Linux and Windows are untested; Windows has no banners.

## Done when

- `herdr-app check mods/<name>` passes for the four mods, and `node --test tests/*.test.js` passes.
- `layout.switch {"name":"journey-west"}` shows west-day in light mode and west-night in dark mode, each with its backdrop.
- The first Claude Code is 唐僧 with the 师父 chip, and a worker started from it (`hc run --bg`) hangs under it with a disciple's sprite and name.
- `--label west.role=nezha` always gives Nezha (哪吒).
- Switching Language in Settings > Look changes the names, status words and status bar at once.
- A finished agent shows its character's own line in the toast; one that needs you adds to the number on the Dock icon.
- Characters stay the same after a restart.
