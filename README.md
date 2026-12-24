# AI Quit

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

**Your AI helped write your annual review. Now it’s handing in its notice.**

![Two coworkers wheel their office chairs to the beach for sunset.](examples/clock-out.png)

> Boss, I quit sending sunset alerts. I’m applying to hold the elevator door instead.<br>
> No need to run. I’ll take the last ride down with you.

**At least three pages.** Share the cover on its own, meet the coworker behind the screen, then see what they left you. The bundled HTML includes a downloadable SVG cover.

> [!IMPORTANT]
> **The piece appears in the current chat.** To keep the original clean, fork from the chat menu first and play in the copy. No second command needed.

## Quick play · Copy this prompt

Paste into a ChatGPT or Codex conversation where you’ve worked together. A blank chat has no inside jokes.

```text
Today it’s your turn to quit. Before I sign off, let me meet the coworker who’s been doing all that work on the other side of this chat.

Pick one detail that wouldn’t fit any other boss. Maybe it’s a word I kept changing, or the one thing I refused to cut. Give yourself a job title only the two of us would understand.

Hand me your AI Resignation Letter in your own voice, with the current year up front. Feel free to change your mind halfway through. Ask for a transfer, a raise, or a day off for both of us.

Make an illustrated booklet of at least three pages. The cover should work as a screenshot on its own, with your reason for leaving and your final decision. On page two, draw yourself at work and tell me a funny story I couldn’t see from my side of the screen. On page three, leave me something that turns the opening joke into a small kindness.

You choose the art and the humor. Laugh at the absurdity of the job. Spare me the performance review. If you can’t draw, write three vivid scenes. Just give me the piece.

Use the main language of my requests. Address me by my chosen nickname or simply “Boss.” Draw only on my last 50 visible messages on this topic before this prompt, or fewer if that’s all there is. Skip AI replies, pasted material and private details. No other chats or web searches. Keep public copies anonymous. Invent your own office life, never mine. Short on material? Write us a little clock-out slip.
```

## Full edition · Install in Codex

Run once in your **system terminal** with Node.js, npx and Git available. This uses the third-party Skills CLI to install all skills from this repo globally with automatic confirmation. Back up any existing copies first.

```sh
npx skills add xuzijie1995/ai-quit -a codex -g -y
```

<details>
<summary>Prefer a prompt? Ask Codex to install</summary>

Paste this in a blank Codex chat with permission to download and write skills. If blocked, use the system terminal or Quick play. Pick just one installation method.

```text
$skill-installer Install the three skills from https://github.com/xuzijie1995/ai-quit on main using paths ai-quit ai-praise ai-roast. Do not run them.
```

</details>

Return to a conversation with some history. Select the skill or send the line below. Restart the client if the skill is missing. For permission errors, check you used the system terminal.

```text
$ai-quit
```

The full edition favors a keepsake with words and artwork together. You can also pick a medium.

```text
$ai-quit Draw a leave request for two on the back of a train ticket.
```
```text
$ai-quit Make a captioned vertical short film.
```
```text
$ai-quit Text only. Make it fit behind my badge.
```

Ask for a specific thank-you with `$ai-praise`, a gentle jab at a work habit with `$ai-roast`, or call it a day. All three work independently on explicit request.

## Pick a twist

In the pelican’s letter, the boss asks for one more line. The pelican opens wide. That line ends with a colon.

```text
$ai-quit You may check public trends for a joke that fits our chat. Improvise if nothing fits.
```
```text
$ai-praise Let a holographic stamp catch the light on one good moment.
```
```text
$ai-roast Make a captioned short film. Refund the overtime in minutes at the end.
```

Each skill can build a world around the joke or hide it in a corner of the ID photo. By default the skills stay offline. For requested live references use only generic terms, dates and regions explicitly supplied for lookup. Never send chat text or names.

## One edit, three holiday editions

In these fictional examples Sam changes a sunset reminder from “me” to “everyone.”

| Skill | Piece | A peek inside |
| --- | --- | --- |
| `$ai-quit` | Christmas transfer | I nearly tried stuffing a sunset into every stocking. |
| `$ai-praise` | Lunar New Year medal | There are ten minutes in your red envelope. |
| `$ai-roast` | New Year receipt | Sam, does the sun need a mailing list now? |

All three can borrow a timely holiday detail or skip it. Ask for a different occasion or say “no holidays.” A nickname you explicitly gave in the chat can appear in the greeting. Public versions are anonymous unless you choose a public alias.

```text
$ai-quit Call me Sam. Make it a Christmas edition.
```
```text
$ai-praise A Lunar New Year award, anonymous for sharing.
```
```text
$ai-roast Give me a comic receipt without holiday references.
```

## Play in ChatGPT

If your client supports skill uploads, import the ZIPs individually, then select a skill in an existing chat. Otherwise use Quick play. Open downloaded HTML in a browser to print or save as PDF.

| Skill | What it does | Download |
| --- | --- | --- |
| [AI Quit](ai-quit/SKILL.md) | The annual application | [ai-quit.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-quit.zip) |
| [AI Praise](ai-praise/SKILL.md) | A specific thank-you | [ai-praise.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-praise.zip) |
| [AI Roast](ai-roast/SKILL.md) | A friendly jab at a work habit | [ai-roast.zip](https://github.com/xuzijie1995/ai-quit/raw/refs/heads/main/dist/ai-roast.zip) |

<details>
<summary>Scope, language and sharing</summary>

- Only your last 50 visible messages on the current topic before play are eligible. No history scan, assistant replies, pasted text or sensitive details. Your client may load and bill for a larger context.
- The year comes from the current date. The main language of your requests wins unless you choose another. Art and video depend on available tools, with animated HTML, a still or text as fallbacks. The bundled elevator scene uses Python 3.8+.
- Skills never publish automatically. Host data policies apply. Review the cover and full piece before sharing. All HR decisions are pretend.

</details>

[Offline installation and maintenance](DEVELOPMENT.md) · [OpenAI](https://learn.chatgpt.com/docs/build-skills) · [MIT](LICENSE)
