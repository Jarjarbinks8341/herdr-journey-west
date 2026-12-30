<p align="center"><img src="docs/cast.png" alt="唐僧、悟空、八戒、沙僧、人形白龙马、哪吒、二郎神、牛魔王、铁扇公主的像素头像" width="900"></p>

# 西游记 · Journey to the West for Herdr

[English](README.md) | 中文

[Herdr](https://herdr.dev) 桌面版的西游记布局：你的主 agent 是唐僧，它派出去的 worker 是徒弟。
改编自 joaovitorwoliveira 的 [Middle-earth for Herdr](https://github.com/joaovitorwoliveira/herdr-middle-earth)（MIT）。

![深色：夜里的火焰山](docs/night-zh.png)

![浅色：敦煌](docs/day-zh.png)

## 角色

- **师父：唐僧。** 同时只有一位。优先给手下有 worker 的 agent，其次给没有上级的 Claude。
- **徒弟：悟空、八戒、沙僧、白龙马、哪吒、二郎神。** 随机分配，全部上场之前不重复。
- **牛魔王和铁扇公主** 只在深色模式下随机登场。两种模式都能用标签指定他们。
- 由师父派出的 worker 会带着头像挂在师父下面；在别的机器上的会标出机器名。

想指定角色，给终端加标签：

```sh
hc run --bg --label west.role=nezha agy     # 启动时指定
hc label t7 west.role=bajie                 # 之后再改
```

可用的名字：`tangseng` `wukong` `bajie` `wujing` `bailongma` `nezha` `erlang` `niumowang` `tieshan`。

| 状态 | 徒弟 | 唐僧 |
|---|---|---|
| 工作中 | 取经路上 → 翻山越岭（10 分钟）→ 深入妖洞（30 分钟）→ 九九八十一难（1 小时） | 调度徒弟 |
| 空闲 | 打坐歇息 | 诵经打坐 |
| 完成 | 取回真经 | 功德圆满 |
| 等你回复 | 求佛祖示下 | 求佛祖示下 |

佛祖就是你。

## 成佛版

<p align="center"><img src="docs/rare.png" alt="九位角色的金框成佛版头像和紫框六耳猕猴" width="900"></p>

每个新 agent 有 10% 的机会抽到成佛版，比如斗战胜佛、净坛使者。悟空另有 1% 的机会其实是**六耳猕猴**。

## 其他

- **语言：** 中文或英文，默认跟随系统，在 Settings > Look 的 Language 里切换。英文界面里，状态单独占一行。
- **背景：** 师徒四人走在取经路上，深色是夜里的火焰山，浅色是敦煌沙漠。仔细看看那个月亮。想要简单一点，在 Settings > Look 的 Backdrop 里换成光点。
- **空间徽章：** 花果山、天宫、龙宫、五行山、火焰山、盘丝洞、灵山。
- **通知：** 每个角色用自己的口吻汇报，比如“悟空：俺老孙回来也！”
- **主题：** 浅色是敦煌，深色是夜里的火焰山。
- **状态栏：** 各状态的人数，以及 Claude、Codex、Gemini 的额度（可在 Settings > Look 关闭）。

## 背景音乐（macOS）

音乐默认关闭。在 **Settings > Look > Music（背景音乐）** 选择“轻柔”或“适中”，点状态栏的 ♪ 暂停或继续播放。

《八十一难》是用代码合成的原创曲目，未使用采样。全曲分五段，从长安启程，踏上西路，妖洞遇险，转入五行山下的孤寂，最后灵山在望。

可将自己的音乐放进 `~/.config/herdr-app/music/journey-west/`。播放器优先选 `bashiyi.*`，其次是 `all.*`，再按文件名排序选第一首。支持 MP3、M4A、AAC、WAV、AIFF 和 FLAC。

## 安装

也可以让你的 agent 从 https://herdr.dev/layouts/Jarjarbinks8341/herdr-journey-west 添加，或者自己安装：

在 macOS、Herdr 0.1.21 和 0.1.23 上测试过。需要 `bash` 和 `python3`。

```sh
git clone https://github.com/Jarjarbinks8341/herdr-journey-west
cd herdr-journey-west
./install.sh
```

被替换的文件会移到 `~/.config/herdr-app/backups/`。如果装了 skillshare 面板，会自动保留。`ctrl-shift-l` 切换布局。

## 修改头像

界面文字都在 `mods/pilgrims/words.js`。改完后把它复制到 `mods/pilgrims-toast/` 和 `mods/pilgrims-status/`，因为 mod 之间不能互相引用文件。

头像均为 48×48 原创像素画，沿用传统扮相和电视剧中的服饰元素，画面中没有使用照片。侧栏和应用内通知以 36×36 显示。重新生成需要 Pillow。

```sh
python3 tools/portraits.py           # 头像、通知图标、README 和布局预览图
python3 tools/portraits.py sheet.png # 同时输出一张总览图
python3 tools/sprites.py             # 空间徽章
python3 tools/scenes.py              # 取经路背景
python3 tools/halftone.py            # 光点背景
node --test tests/*.test.js
```

## 许可证

MIT，见 [LICENSE](LICENSE)。
