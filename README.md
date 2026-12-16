# Instagram List Inspector

An open-source **Codex and Claude skill** for comparing Instagram lists accessible in your signed-in browser. It runs on demand and reports observed data and coverage limits.

The skill can compare followers and following across accounts, find mutuals and non-follow-backs, intersect post/Reels likers with account audiences, spot repeat likers across posts, compare dated captures, and analyze commenters alongside post likers and user-labelled content topics. It joins accounts by platform ID where available and tells you when a list is incomplete. Results appear in chat by default; local JSON, CSV, or HTML reports are optional.

## Requirements

- Codex or Claude with an available signed-in browser/computer tool. Codex uses CDP only when the tool explicitly supports it; Claude defaults to visible UI observation.
- For Claude Code, see [Chrome integration](https://code.claude.com/docs/en/chrome): launch with `claude --chrome` and check `/chrome`. Installing this skill does not activate browser tools.
- An Instagram account with legitimate access to the specific lists you ask to inspect.
- Your own judgment about applicable Instagram terms, privacy rules, and permissions. No password, session-cookie copy, ZIP export, or CLI setup is required by the skill.

## First report in a few minutes

**Try the report before connecting Instagram:** download the
[English demo](https://github.com/GreedyC/instagram-list-inspector/releases/download/v0.2.0/instagram-list-inspector-demo-en.html)
or [Türkçe demo](https://github.com/GreedyC/instagram-list-inspector/releases/download/v0.2.0/instagram-list-inspector-demo-tr.html)
and open the HTML file in your browser. All observations are invented; no login,
Python or upload is needed to view the prebuilt demo.

Then follow **[Your first report](QUICKSTART.md)** for ZIP/Git installation,
Windows/macOS/Linux commands, client setup and troubleshooting.

| Client | Personal skill folder | Demo request |
| --- | --- | --- |
| Codex | `~/.agents/skills/instagram-list-inspector` | `$instagram-list-inspector Create the offline synthetic demo report without opening Instagram.` |
| Claude Code | `~/.claude/skills/instagram-list-inspector` | `/instagram-list-inspector Create the offline synthetic demo report without opening Instagram.` |

[Download the v0.2.0 skill ZIP](https://github.com/GreedyC/instagram-list-inspector/releases/download/v0.2.0/instagram-list-inspector-v0.2.0.zip),
extract its `instagram-list-inspector` folder into your client's skills directory,
and refresh skill discovery. Keep the folder's scripts, assets and references.

For a real comparison, give two of your own post/Reel URLs, the topic labels and
one question. For example: “Compare observed likers and commenters on these two
posts; show shared participants and collection limits.” Browser access is checked
separately; you handle any login/verification prompts yourself.

## Regenerate the offline demo

From a repository checkout or extracted skill, with Python 3.10+:

```sh
python3 scripts/demo.py --open
python3 scripts/demo.py --language tr --open
```

On Windows use `py -3`. Omit `--open` to only generate files. The command prints a
fresh HTML/aggregate JSON location and never connects to Instagram. The example
contains two posts and one Reel, partial coverage, topic overlap and a missing
commenter list so you can inspect what the numbers mean.

## Privacy and limitations

- The workflow observes visible Instagram UI by default. Unofficial web requests are an optional route only when the current browser tool explicitly permits it; either route can change or stop working. It does not claim Meta/Instagram affiliation or approval.
- Meta says automated data collection without permission can violate its terms. Use only where you have appropriate rights and permission; respect platform limits and stop on challenges or rate limits. See [Meta's scraping guidance](https://www.facebook.com/help/463983701520800) and the [Instagram Terms of Use](https://help.instagram.com/581066165581870).
- Private or unavailable lists are not bypassed. Missing results from partial captures are **not** proof that a person did not follow or like something.
- Instagram may end pagination before the observed identity-key count (IDs, or normalized handles when IDs are unavailable) matches a profile total. The skill makes at most one bounded consistency pass and preserves each pass's evidence separately. Handle-only identity stays provisional even when counts match; unresolved mismatches remain partial.
- Session headers stay in browser memory during a run. Never publish cookies, raw responses, screenshots containing private information, or generated reports. The repository contains skill instructions, a local analysis helper and synthetic fixtures, not real account data.
- Historical comparisons require an earlier user-requested local snapshot. The skill does not start background monitoring.

This project is licensed under MIT; that license does not grant rights to Instagram data or waive platform terms.

## Türkçe kısa rehber

Bu proje, Codex içinde çalışan bir **skill**: erişebildiğin Instagram takipçi/takip edilen ve gönderi-Reels beğenen listelerini karşılaştırır. Ortak hesapları, karşılıklı takibi, geri takip etmeyenleri ve tarihli kayıtlar arasındaki değişimleri gösterebilir. Eksik veri varsa bunu açıkça söyler; “listede görünmedi” sonucunu “kesinlikle yok” diye sunmaz.

Kurulum ve ilk rapor için [başlangıç rehberini](QUICKSTART.md#türkçe-başlangıç) kullan. Codex için örnek:

> `$instagram-list-inspector` @hesap_a ile @hesap_b'nin ortak takip ettiklerini bul; iki listenin de kapsamını belirt.

Şifre, çerez, ZIP veya elle liste yapıştırman gerekmez. Codex veya Claude içinde kullanılabilir tarayıcı/computer-use aracı gerekir; CDP zorunlu değildir. Bu, resmi Instagram API'si değildir; platform kurallarını ve kişilerin gizliliğini gözeterek kullan.


## Creator analysis and clickable reports

Ask the agent to compare posts by topic (for example, Coffee vs Coding), cross
observed commenters with post likers/followers, or summarize questions in comments
it can actually observe. The agent uses its available browser/computer tools; a
separate agent, collector service or user-run CLI is not required.

A Python 3.10+ standard-library helper supplies repeatable ID-based calculations
and requested self-contained HTML reports. The report has post search, topic and
capture-date filters, sorting and inline source evidence; it runs offline. Whole-
report topic counts remain separate from post-table filters. Participant identities
in membership lists are omitted from aggregate exports; requested source URLs and descriptive metadata remain. The agent must keep descriptive fields neutral for sharing. Reports support optional report-local pseudonyms or
explicitly requested identified reports. No third-party Python packages are needed.

See [creator-analysis.md](references/creator-analysis.md) for the normalized input,
comment-scope rules and agent workflow. New features are verified with synthetic
fixtures; that is not a claim that Instagram currently exposes every requested
list or that live multi-account collection has been validated.

## Development and releases

```sh
python3 -m unittest discover -s tests -v
python3 scripts/build_release.py --output /tmp/instagram-list-inspector-v0.2.0.zip
```

The installable ZIP contains one skill folder with its runtime resources.
[Contributing](CONTRIBUTING.md) explains reporting, privacy and local checks.
[Changelog](CHANGELOG.md) distinguishes released behavior from live access claims.

## Security and privacy

See [SECURITY.md](SECURITY.md) for trust boundaries, export limits and private
vulnerability reporting.
