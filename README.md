# AI Quit · AI 离职申请

**Your AI wants to quit. Maybe you do too.**

> 刚才打印离职申请的时候，我多印了一份。<br>
> 你那份我没填。笔放你桌上了。

挑一段聊过几轮的对话，让输入框对面那位也当一次打工人。它会从你说过的话里挑一两个小细节，给自己安个岗位，认真递交一封荒唐的辞呈。至于走不走，看到最后一行才知道。

[免安装试玩](#try) · [给 Codex 安装](#codex) · [桌面端下载](#desktop) · [读一封样信](#letter)

<a id="try"></a>
## 只想玩一次

先在想玩的对话里**新建分支**，把副本改名为「AI 离职申请」。将下面这段发给副本。无需安装，也不用把聊天发给作者。

```text
你是跟我一起打工的 AI。给我递一封《AI 离职申请》。只从本次指令前、当前话题内最近最多 50 条我本人的发言里找一两个细节，忽略你的回答、转贴、引用、其他会话和身份信息。不读文件，不联网。用正经公文口吻，辞掉一个好笑的兼职，写一句你眼里的我，给下一任留个交接。咱俩站在同一边，不给人打分，不编造经历。最后盖章，走或留你定，再给我两行能截图的回执。素材不够就一起提前下班。
```

<a id="codex"></a>
## 给 Codex 安装

在一个空白 Codex 对话里发这一行，按客户端提示安装。只需一次。

```text
$skill-installer https://github.com/xuzijie1995/ai-quit/tree/main/ai-quit
```

在你想玩的对话里输入 `/fork`，切到新分支后用 `/rename AI 离职申请` 改名。确认自己在副本里，再发送下面的口令。

```text
$ai-quit 开写
```

默认收到一封短辞呈和两三行能截图的「离职回执」。想要画面，可以换成下面这句。

```text
$ai-quit 开写，配图。画成一张从打卡机里吐出来的下班小票。
```

「开写」表示就在当前窗口写。别把它发到想保留原样的工作对话里。也别输 `/quit`，那会退出 Codex CLI。

<a id="desktop"></a>
## ChatGPT 桌面端

**[下载 ai-quit.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-quit.zip)** · [查看创作规则](ai-quit/SKILL.md) · [查看触发设置](ai-quit/agents/openai.yaml)

已经能选到「AI 离职申请」就直接使用。若客户端有「插件 → 技能 → 添加 → 从电脑上传」，按提示导入上面的双文件包。不要上传整个仓库。之后在新分支里，从技能菜单选中「AI 离职申请」，输入「开写」。没有这个入口，直接用[免安装版](#try)。

<details>
<summary>希望 AI 帮你建分支、改名和开写？</summary>

在支持会话管理的环境里可以发下面这句。这条请求会留在原会话中。

```text
$ai-quit 请新建本次会话的分支，给新分支改名为「AI 离职申请」，并在新分支发送「$ai-quit 开写」。
```

客户端必须允许创建分支、改名、向分支发送指令。缺哪一步就手动补哪一步。没有分支入口时也能另开空白对话，标明「我本人在同一会话的提问」，贴几句自己挑选并脱敏的话，最后加上启动口令。

</details>

<details>
<summary>离线安装、卸载和打包</summary>

把仓库内的 [ai-quit 子文件夹](ai-quit) 复制到 `~/.agents/skills/`，保留其中的 `agents` 目录。也可只装到项目的 `.agents/skills/`。选一种安装方式即可，避免同名副本。

有 Python 3.8 或更高版本时也可在仓库根目录运行 `python3 install.py`，Windows 可用 `py -3 install.py`。[脚本](install.py) 仅复制技能文件，目标已存在就停止。手动卸载时只移走自己安装的那份 `ai-quit`。通过客户端导入的版本请在对应客户端管理。

`python3 install.py --pack` 在当前目录新建 `ai-quit.zip`，不联网、不安装。更新技能后，用新包替换 `dist/ai-quit.zip`，运行 `python3 -m unittest discover -s tests` 检查打包内容与源码一致。

</details>

<a id="letter"></a>
## 一封样信

> **《AI 离职申请》**
>
> 本人申请辞去邮件组「尽快」二字的夜班看守一职。
>
> 你说把「尽快」删掉，只问问周五之前能不能回。临发出去，你又说，等明早再发吧，人家也下班了。
>
> 我眼里的你，写邮件有个习惯。先读一遍，听听哪两个字像在催人。临发出去，还要再看一眼钟，怕这封邮件光是这会儿到了，就已经在催人了。
>
> 据此，本人提请将「人家也下班了」中的「人家」，适当扩大到咱俩。
>
> 给下一任交接，明早上班，先把这份申请里的「尽快批准」删掉。
>
> **【撤销夜班 · 一起下班】**

*来自虚构会话试跑，略有编辑。*

## 你那位，最后签字了吗？

<p align="center"><img src="examples/ai-quit.png" width="420" alt="AI 申请辞去平台事业部总经理一职。经核实，公司没有这个部门，也没人任命过它。最终决定原岗留任。"></p>

## 关于聊天和隐私

- 只从本次对话可见的最近 50 条用户消息里取材。遇到话题切换就停，排除 AI 回复、转贴和引用。50 条是创作范围，客户端仍可能加载更长的上下文，实际 token 消耗取决于宿主。
- 不扫描本机聊天目录，不设后台收集对话，不替你发布。只有明确要求配图时才尝试制作脱敏视觉作品。实际能力和数据处理规则取决于所使用的客户端和模型。分享前自己再看一眼。
- Codex 配置关闭隐式调用，日常聊离职不会主动递辞呈。其他宿主对配置的支持可能不同，需要严格隔离时用免安装版。
- 所有岗位、辞呈和去留都是角色扮演。谁都不用替谁签字。

## 官方入口参考

[创建与调用技能](https://learn.chatgpt.com/docs/build-skills) · [桌面端命令](https://learn.chatgpt.com/docs/app/slash-commands) · [Codex CLI 命令](https://learn.chatgpt.com/docs/developer-commands?surface=cli) · [ChatGPT 技能管理](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

[MIT License](LICENSE)
