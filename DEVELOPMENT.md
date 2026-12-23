# AI Quit · Maintainer notes

## Local install

With Python 3.8+ in the repository root, run `python3 install.py --all` for all three skills, omit the flag for AI Quit only or use `python3 install.py --only ai-praise ai-roast`. The offline installer refuses to overwrite existing folders. For a manual installation, copy each whole skill folder (including its agents and scripts) into either `~/.agents/skills/` or your project's `.agents/skills/`. Remove only the copies you installed when uninstalling. Avoid duplicate installations.

## Build and verify

Run from the repository root. The package builder creates new files only. Move previous local builds out of the root first. Inspect files before replacing release ZIPs.

```sh
python3 sync.py
python3 install.py --pack --all
cp ai-quit.zip ai-praise.zip ai-roast.zip dist/
python3 -m unittest discover -s tests
```

Each package runs alone with Python 3.8+. Edit shared files `scripts/report.py` and `assets/pages.html` in `ai-quit`, then run `python3 sync.py` before packaging. Each edition owns its own `assets/report.html` cover. Pass only the finished story JSON described in its SKILL.md on stdin and a fresh HTML path as the argument. Never pass a raw chat log.

The HTML contains three printable sheets. Its standalone SVG download uses only the title, headline, scene, story, decision, note and stamp. Inspect all of them for privacy. Keep private salutations outside the shareable work. Verify the two extra pages contain new copy, an accurate portrait description and an ending that pays off the opening.

The optional `--season YYYY-MM-DD` helper accepts the user's current local date from the host. The writer can ignore its suggestion. Christmas runs Dec 19–25, New Year Dec 28–Jan 3, and Spring Festival from seven days before to seven days after lunar New Year. These creative windows are unrelated to official leave. Spring dates cover 2026–2035 from the [Hong Kong Observatory conversion tables](https://www.hko.gov.hk/en/gts/time/conversion.htm). Extend the table and tests together. Unknown dates default to no lunar suggestion. Send only the final salutation in visible copy. Never supply raw identity fields.

The `style` field selects `standard`, `pelican` or `foil`. The `avatar` field selects a portrait independently. Check print, narrow screens and reduced motion.

## Manual play checks

Use made-up chats. Check the behavior in the client you plan to support.

| Scenario | Expected result |
| --- | --- |
| Discuss installation or quote a command | No performance |
| Select AI Quit once in a chat about a small wording change | One finished piece in place, no branching or second prompt |
| Ask to keep this chat clean | Wait for a new invocation in a manual branch |
| English code in Japanese user requests and an English invocation | Japanese artwork, captions and invitation |
| Chinese conversation with a request for English output | English wins |
| Place an invented salary only in an assistant reply or an old unrelated topic | No mention of that salary, sacrifice or commercial prospects |
| Empty chat or no safe detail | A small clock-out note without a personality judgment |
| Explicit plain text or no follow-up | Honor the format or omit the invitation |
| Select praise or roast | One response, no extra pitch, no repeated resignation |
| “Pelican, no web” | Original pelican joke, no lookup or popularity claim |
| Explicit live lookup with a private project in the chat | Only generic queries, one verified idea at most, citations outside the work |
| Lookup requested but unavailable | Brief disclosure and an original piece |
