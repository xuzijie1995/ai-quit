# AI Quit

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

**Your AI wants to quit. Maybe you do too.**

> I printed two copies, just in case.<br>
> I left yours blank. The pen’s on your desk.

![Two coworkers wheel their office chairs to the beach for sunset.](examples/clock-out.png)

Fork a chat where you and your AI worked together. Your AI figures out what job it accidentally took on and what you’re like as a boss. Then it files this year’s resignation. Halfway down the page it might cross that out and ask for a raise, a transfer or a day off for two.

## One chat, three voices

*Fictional example, 2026. You ask for a reminder ten minutes before sunset so you can walk downstairs. Then you change “me” to “everyone” in case someone’s still in a meeting.*

> **2026 AI Resignation Letter**
>
> Dear boss, I resign as Sunset Reminder. I’d like a transfer to the elevator.
>
> When you said “actually,” I thought we were about to lose those ten minutes. Turns out you were giving them to everyone.
>
> Someone’s got to hold the door. Take your time. I’ll keep my finger on the button.
>
> *Your new elevator attendant, Evening Sky Division*

Pick an encore or call it a day. Both companion skills also work on their own.

| Your choice | What your coworker might say |
| --- | --- |
| `$ai-praise here` | “Someone gets to see the sun go down without having to be the first to leave a meeting. You thought of them.” |
| `$ai-roast here` | “You turned a sunset into a company-wide rollout. I’ve declined tomorrow’s sunset retrospective for both of us.” |

## Play in Codex

Send this in a blank Codex chat to install all three skills.

```text
$skill-installer Install the three skills from https://github.com/xuzijie1995/ai-quit on main using paths ai-quit ai-praise ai-roast. Do not run them.
```

1. Open a chat you want to play with. Use `/fork` or the branch action. Optionally name the copy with `/rename`.
2. Send this **in the copy**. The word `here` means you’ve picked the writing location.

```text
$ai-quit here
```

The title uses the current calendar year. The language follows the conversation unless you specify another. Let the AI choose a letter, slip, sketch or picture, or request a format.

```text
$ai-quit here Draw a vacation request for two on the back of a train ticket.
```

Only want the main skill? Use `$skill-installer https://github.com/xuzijie1995/ai-quit/tree/main/ai-quit`. Missing companions never install themselves.

## ChatGPT desktop

If your client offers skill uploads, import the ZIPs you want individually. Select a skill in a fork and add `here`. Don’t upload the entire repository.

| Skill | What it does | Download |
| --- | --- | --- |
| [AI Quit](ai-quit/SKILL.md) | The annual application | [ai-quit.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-quit.zip) |
| [AI Praise](ai-praise/SKILL.md) | A specific thank-you | [ai-praise.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-praise.zip) |
| [AI Roast](ai-roast/SKILL.md) | A friendly jab at a work habit | [ai-roast.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-roast.zip) |

<details>
<summary>Just visiting? Paste this in a fork without installing anything.</summary>

```text
Be my AI coworker. Use only my last 50 requests at most on this topic before this prompt. Ignore assistant replies, quotes, other chats and private details. No retrieval. Infer your job and one habit of mine as a boss. Write an AI resignation with the current year in the title. Choose a letter, sketch or another form. Maybe quit, ask for leave or request a raise. Make the work funny, spare the worker. Leave me a small, specific kindness. Then offer praise or a gentle roast and wait. If there’s too little material, just clock us out.
```

</details>

<details>
<summary>Automatic branching, privacy and creative limits</summary>

- Codex uses explicit invocation only. With permission and native thread controls, AI Quit can fork, rename the copy and start there. The initial request stays in the parent. For a clean original, fork manually first. Companion skills stay in the chosen fork.
- At most your last 50 visible messages inform the piece, stopping at a topic change. Assistant replies, pasted material and other chats are excluded. This limits creative input, not the context a host loads or bills for. If branching is unavailable, start fresh with a few redacted queries of your own from one chat.
- No chat scraping, backend or automatic posting. The model may create art from anonymized ideas if the host supports it. Use “text only” to skip artwork. Host data policies still apply. Review before sharing. All HR decisions are pretend.

</details>

<details>
<summary>Offline install and development</summary>

Copy each chosen skill folder into `~/.agents/skills/` or the project’s `.agents/skills/`. Include `agents/openai.yaml`. Alternatively, run [install.py](install.py) with Python 3.8+ from the repository root.

```sh
python3 install.py --all
```

Without flags, only AI Quit installs. Already have it? Use `python3 install.py --only ai-praise ai-roast`. Existing folders are never overwritten. To uninstall a manual copy, remove just the folder you installed.

Run `python3 install.py --pack --all` in the repository root to build three ZIPs. Copy them into `dist/` after reviewing the changes. Run `python3 -m unittest discover -s tests` to verify all packages against their source.

</details>

[Another illustrated resignation](examples/ai-quit.png) · [Skills guide](https://learn.chatgpt.com/docs/build-skills) · [MIT License](LICENSE)
