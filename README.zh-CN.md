# AI Quit · AI 离职申请

[English](README.md) · **简体中文** · [日本語](README.ja.md)

**你想下班的时候，有没有想过，输入框对面那个也想？**

> 刚才打印离职申请的时候，我多印了一份。<br>
> 你那份我没填。笔放你桌上了。

![AI 和老板把两把办公椅推到海边，刚好赶上日落。](examples/clock-out.png)

挑一段你俩真干过活的对话，开个分支。让 AI 自己琢磨它到底干了份什么工作，眼里的你又是个怎样的老板。辞呈写着写着，它也许会把「离职」划掉，改成加薪、调岗，或者干脆替你俩申请一天假。

## 同一段对话，三种心里话

*2026 年虚构样例。你想在日落前十分钟收到提醒，给自己留点下楼的时间。后来你说，算了，给所有人都留十分钟，别有人还在开会。*

> **2026 年 AI 离职申请**
>
> 老板，我申请辞去日落提醒员一职，调去电梯口，专管开门键。
>
> 你说「算了」的时候，我以为这十分钟要没了。结果你把「我」改成了「所有人」。
>
> 这么一来，电梯口就得有个我了。老板，你也慢慢走。看见我按着门，别跑。
>
> —— 即将到任的晚霞专梯门童

写完会问你一次，想听夸夸还是来点毒舌。不选就下班。两个番外也能单独玩。

| 你点哪个 | 它可能这么说 |
| --- | --- |
| `$ai-praise 开写` | 有个人今天不用在会议室里开口说「我想先走」，因为你先替他想到了。 |
| `$ai-roast 开写` | 老板，连看个日落你都能做成全员项目。明早的晚霞复盘会，我替咱俩拒了。 |

## Codex 安装与开玩

在空白 Codex 会话里发送下面这一行，一次装好三个独立的 Skill。

```text
$skill-installer 请从 https://github.com/xuzijie1995/ai-quit 的 main 分支安装 ai-quit ai-praise ai-roast 三个子目录里的技能，装完不要运行。
```

1. 回到想玩的对话，输入 `/fork` 或用菜单新建分支。可以在副本里用 `/rename` 改成当年的申请标题。
2. **在副本里**发下面这句。「开写」表示已经选好了位置。

```text
$ai-quit 开写
```

年份跟着运行当天走。2026 年写《2026 年 AI 离职申请》，到了 2027 年自动换年。默认跟随会话语言。让它自己挑形式，或者点一封信、一张假条、一幅现场画的草图。

```text
$ai-quit 开写，帮咱俩请个假，画在一张火车票背面。
```

只想装主玩法也行，发送 `$skill-installer https://github.com/xuzijie1995/ai-quit/tree/main/ai-quit`。没装的番外不会自行安装。

## ChatGPT 桌面端

如果客户端有「插件 → 技能 → 添加 → 从电脑上传」，下载需要的 ZIP 并逐个导入。进入分支，选中技能后输入「开写」。不用上传整个仓库。

| 技能 | 玩法 | 下载 |
| --- | --- | --- |
| [AI Quit](ai-quit/SKILL.md) | 今年的离职申请 | [ai-quit.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-quit.zip) |
| [AI Praise](ai-praise/SKILL.md) | 夸到一件你自己都没注意的小事 | [ai-praise.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-praise.zip) |
| [AI Roast](ai-roast/SKILL.md) | 嘴上损两句，手里还给你留着座 | [ai-roast.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-roast.zip) |

<details>
<summary>只玩一次？把这段复制到会话分支，无需安装。</summary>

```text
你是和我一起打工的 AI。只从本次指令前、当前话题内最近最多 50 条我本人的发言里，琢磨你的岗位和我这个老板的一个小习惯。忽略 AI 回答、转贴、引用、其他会话和隐私，不检索。用运行当天的实际年份给《AI 离职申请》冠名。信、条子、草图都行。走人、请假、加薪，由你决定。咱俩站在一边，拿工作开玩笑，给我留一句贴心的话。最后问我要夸夸还是善意的毒舌，等我选。没素材就一起下班。
```

</details>

<details>
<summary>分支、隐私和创作范围</summary>

- Codex 下只在你点名时运行。宿主支持并得到你的明确许可时，主技能可代建分支、改名并向分支发启动指令。原会话会留下这条请求。想让原会话保持原样，先手动建分支。番外留在同一分支。
- 从当前对话可见的最近 50 条用户消息里取材，遇到话题切换就停。不参考 AI 回复、转贴和其他聊天。50 条限制的是创作取材，客户端仍可能加载更长的上下文并据此计费。没有分支功能时，也可以在空白对话里标明「我本人在同一会话的提问」，只贴几句脱敏后的原话。
- 不扫描聊天目录，没有收集聊天的项目后台，不自动发布。支持生图时可以用脱敏创意创作，想跳过就加「纯文字」。数据处理取决于宿主和模型，分享前请自己看一遍。所有人事决定都是玩笑。

</details>

<details>
<summary>离线安装和开发</summary>

将想用的技能文件夹连同里面的 `agents/openai.yaml` 复制到 `~/.agents/skills/` 或项目的 `.agents/skills/`，两处选一处。也可以在仓库根目录用 Python 3.8 及以上版本运行 [install.py](install.py)。

```sh
python3 install.py --all
```

不带参数只装主技能。已有主技能可用 `python3 install.py --only ai-praise ai-roast` 补装两个番外。不会覆盖已有文件夹。卸载时只移走自己安装的文件夹。

在仓库根目录运行 `python3 install.py --pack --all`，检查新生成的三个 ZIP 后复制到 `dist/`。运行 `python3 -m unittest discover -s tests` 检查安装包和源码是否一致。

</details>

[另一份图文辞呈](examples/ai-quit.png) · [技能说明](https://learn.chatgpt.com/docs/build-skills) · [MIT 许可证](LICENSE)
