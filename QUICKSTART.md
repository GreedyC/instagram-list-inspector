# Your first report

Start with the offline demo, then choose one small question about your own posts.
The demo uses invented observations. It proves the local report works; it is not
proof that Instagram will expose a particular account or a complete list.

## 1. Try it without installing anything

Download one HTML file from [v0.2.0](https://github.com/GreedyC/instagram-list-inspector/releases/tag/v0.2.0):

- [English demo](https://github.com/GreedyC/instagram-list-inspector/releases/download/v0.2.0/instagram-list-inspector-demo-en.html)
- [Türkçe demo](https://github.com/GreedyC/instagram-list-inspector/releases/download/v0.2.0/instagram-list-inspector-demo-tr.html)

Open the downloaded file in a browser with JavaScript enabled. No Instagram
account, Python, extension, upload or network connection is needed to view it.
The source URLs are fictional: do not use them to open real Instagram posts.

Try these three actions:

1. Select **Coffee**: two of the three post/Reel rows remain. Topic totals above
   the table still describe the whole report.
2. Search for **NO_MATCH**: the table shows its empty state. Reset restores all
   three rows.
3. Open **View evidence / Kanıtı gör** on a row: observed counts, source totals
   and stopping reasons explain its coverage. A missing commenter list is
   shown as a dash (**—**), not zero commenters.

The example has one Reel and two posts. Two known IDs repeat across the Coffee
posts; one known ID appears across Coffee and Coding. The Coffee post's liker
capture is partial (five of eight displayed accounts). These are toy counts,
not audience reach or an estimate of unobserved people.

## 2. Install the skill

Choose a client. Installing the files does not install or enable browser tools.
Personal Claude Code skills do not automatically install into Claude Cowork or
cloud sessions. See the [official Claude skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load).

### Download the ZIP (no Git required)

Download [instagram-list-inspector-v0.2.0.zip](https://github.com/GreedyC/instagram-list-inspector/releases/download/v0.2.0/instagram-list-inspector-v0.2.0.zip).
Extract the included `instagram-list-inspector` folder into one location:

| Client | Folder containing the extracted skill folder |
| --- | --- |
| Codex | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |

On Windows, `~` means your user profile directory. The final layout must be
`<skills directory>/instagram-list-inspector/SKILL.md`, not a nested copy of that
folder. Keep the accompanying `scripts`, `assets` and `references` directories.
Do not replace an existing installation before checking for your own edits.

### Or clone the released version

macOS / Linux, Codex:

```sh
git clone --branch v0.2.0 --depth 1 https://github.com/GreedyC/instagram-list-inspector.git "$HOME/.agents/skills/instagram-list-inspector"
```

macOS / Linux, Claude Code:

```sh
git clone --branch v0.2.0 --depth 1 https://github.com/GreedyC/instagram-list-inspector.git "$HOME/.claude/skills/instagram-list-inspector"
```

Windows PowerShell, Codex (use `.claude` instead of `.agents` for Claude Code):

```powershell
git clone --branch v0.2.0 --depth 1 https://github.com/GreedyC/instagram-list-inspector.git "$env:USERPROFILE\.agents\skills\instagram-list-inspector"
```

Codex's documented personal directory is `~/.agents/skills/`. If an earlier
installation is in `~/.codex/skills/`, check the client and preserve local edits
before moving it; avoid keeping two copies with the same skill name. Restart or
refresh your client's skill discovery after installation. Check the available
skills if the name does not appear.
[Codex skill locations](https://developers.openai.com/codex/skills/).

## 3. Ask the agent to run the demo

Python 3.10+ is required to generate a report. The downloaded HTML in step 1
needs no Python. No third-party Python package is needed.

In Codex:

> $instagram-list-inspector Create the offline synthetic demo report. Open the local HTML and explain one overlap and one coverage limitation. Do not open Instagram.

In Claude Code:

> /instagram-list-inspector Create the offline synthetic demo report. Open the local HTML and explain one overlap and one coverage limitation. Do not open Instagram.

The agent uses `scripts/demo.py` from the installed skill. It creates a fresh
temporary directory containing `demo.html` and an aggregate `demo.json`, then
returns their local file links. If the agent cannot execute local scripts, use step 1.
Browser availability for opening the file is checked separately.

To run the same demo yourself from an extracted skill or repository checkout:

```sh
python3 scripts/demo.py --open
python3 scripts/demo.py --language tr --open
```

On Windows use `py -3` instead of `python3`. Omit `--open` to generate files
without opening a browser. `--output-dir PATH` chooses the output directory;
existing `demo.html` or `demo.json` files are never overwritten.

## 4. Ask one real question

First check that the agent actually has a browser/computer tool and that you can
access the selected sources. In Claude Code, follow the [Chrome setup guide](https://code.claude.com/docs/en/chrome),
start with `claude --chrome` and inspect `/chrome`. In Codex, use the browser tools
provided by your current environment; this skill does not add a browser connector.

Replace both example URLs with your own post/Reel URLs. Give the topic labels
you want compared:

> Compare the observed likers and commenters on [my Coffee post URL] and [my Coding Reel URL]. Report shared participants and collection limits. Keep the answer in chat; do not save participant lists.

Prefix that request with `$instagram-list-inspector` in Codex or
`/instagram-list-inspector` in Claude Code. Start with two posts, not an entire
account. If you want a file, explicitly ask for an aggregate local HTML report.

You handle login and verification in the browser. Do not send the agent a password
or copied cookie. Missing access or a partial list must stay visible in the answer.
A second report can compare dates only when an earlier requested snapshot exists.

## If something stops you

| What you see | Next step |
| --- | --- |
| Skill missing | Check the folder layout and the client's skill list; refresh discovery. |
| Destination folder already exists | Keep it, inspect local changes, and update intentionally. Do not delete it to make clone succeed. |
| No browser/computer tool | The offline demo still works. Connect a supported browser integration before requesting live observation. |
| HTML looks empty | Open the downloaded file in a browser, not GitHub's source preview; enable JavaScript or ask for the JSON summary. |
| `demo output already exists` | Choose another `--output-dir`, or omit it for a fresh temporary directory. |
| Login, challenge, or access denial | Complete required manual login/verification; collection stops on challenges and rate limits. |
| Fewer rows than a displayed total | Treat the capture as partial; do not infer that unseen people are absent. |

For a reproducible problem, see [Contributing](CONTRIBUTING.md). Share synthetic
inputs or redacted steps, not real participant lists or session material.

## Türkçe başlangıç

Önce yukarıdaki **Türkçe demo** HTML dosyasını indirip tarayıcıda aç. Instagram'a
giriş gerektirmez; bütün hesaplar ve gönderiler uydurmadır. Coffee filtresini,
aramayı, sıfırlamayı ve satır içi kanıtları dene.

Skill kurulunca Codex'te `$instagram-list-inspector`, Claude Code'da
`/instagram-list-inspector` ile başlat. “Instagram'ı açmadan çevrimdışı sentetik
demo raporunu oluştur ve kapsam sınırlarını açıkla” demen yeterli. Gerçek kullanımda
kendi iki gönderi/Reels bağlantını ve karşılaştırmak istediğin konuları ver.
