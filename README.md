<p align="center"><img src="docs/cast.png" alt="Pixel sprites of Tang Sanzang, Sun Wukong, Zhu Bajie, Sha Wujing, Nezha, Erlang Shen, the Bull Demon King and the White Dragon Horse" width="900"></p>

# Journey to the West for Herdr · 西游记

English | [中文](README.zh.md)

A Journey to the West layout for the [Herdr](https://herdr.dev) desktop app: your lead agent is Tang Sanzang, and the workers it starts are his disciples. Adapted from [Middle-earth for Herdr](https://github.com/joaovitorwoliveira/herdr-middle-earth) by joaovitorwoliveira (MIT).

![The Flaming Mountains by night](preview.png)

![Dunhuang by day, in Chinese](docs/day-zh.png)

## The cast

- **The master: Tang Sanzang.** One at a time. An agent with workers of its own comes first, then a Claude that nobody started.
- **The disciples: Sun Wukong, Zhu Bajie, Sha Wujing, the White Dragon Horse, Nezha and Erlang Shen.** Drawn at random; nobody repeats while someone is free.
- **The Bull Demon King** only joins in dark mode.
- Workers hang under the agent that started them, sprite and all, with the machine's name when they run on another one.

To pick a character yourself, label the terminal:

```sh
hc run --bg --label west.role=nezha agy     # when starting it
hc label t7 west.role=bajie                 # or later
```

Names: `tangseng` `wukong` `bajie` `wujing` `bailongma` `nezha` `erlang` `niumowang`.

| State | Disciples | Tang Sanzang |
|---|---|---|
| Working | On the road → Over the mountains (10 min) → In the demon's cave (30 min) → 81 Tribulations (1 h) | Directing |
| Idle | Meditating | Chanting |
| Done | Scripture won | Enlightened |
| Needs you | Asks the Buddha | Asks the Buddha |

The Buddha is you.

## Enlightened editions

<p align="center"><img src="docs/rare.png" alt="The sprites in gold with a halo" width="900"></p>

Every new agent has a 10% chance of its enlightened edition, such as the Victorious Fighting Buddha. Sun Wukong has a 1% chance of really being the **Six-Eared Macaque**.

## Also

- **Language:** English or Chinese. It follows your system; change it under Language in Settings > Look.
- **Backdrop:** the pilgrims on the road, past the Flaming Mountains by night and through the Dunhuang dunes by day. Look twice at the moon. Settings > Look > Backdrop has a plain glow instead.
- **Space emblems:** Flower Fruit Mountain, the Heavenly Palace, the Dragon Palace, Five Elements Mountain, the Flaming Mountains, the Silken Web Cave and Vulture Peak.
- **Toasts:** each character reports in its own words. "Sun Wukong: Old Sun is back!"
- **Status bar:** agents by state, plus your Claude, Codex and Gemini limits (switch it off in Settings > Look).

## Install

Ask your agent to add https://herdr.dev/layouts/Jarjarbinks8341/herdr-journey-west, or run it yourself. Tested on macOS with Herdr 0.1.21 and 0.1.23; needs `bash` and `python3`.

```sh
git clone https://github.com/Jarjarbinks8341/herdr-journey-west
cd herdr-journey-west
./install.sh
```

Anything it replaces moves to `~/.config/herdr-app/backups/`. A skillshare panel is kept if you have one. `ctrl-shift-l` switches layouts.

## Make it yours

The words are in `mods/pilgrims/words.js`. After a change, copy it over the ones in `mods/pilgrims-toast/` and `mods/pilgrims-status/`: mods can't import each other's files.

The sprites are 24x24 character grids in `tools/sprites.py`, all drawn in code.

```sh
python3 tools/sprites.py sheet.png   # redraw, with a contact sheet (needs Pillow)
python3 tools/cast.py                # the strips above
python3 tools/scenes.py              # the road scenes
python3 tools/halftone.py            # the plain glow
node --test tests/*.test.js
```

## License

MIT, see [LICENSE](LICENSE).
