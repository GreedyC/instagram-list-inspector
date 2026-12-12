# Offline first report

Use this path only for a requested demo or example with no live targets. It
requires local Python 3.10+ execution; it does not require a browser integration,
an Instagram session, network access, or a separate agent.

Locate `scripts/demo.py` relative to this skill, not the current project. Run it
with the available Python 3.10+ interpreter. Use `--language tr` for a Turkish
report, otherwise the default English report. Without `--output-dir`, the script
creates a fresh temporary directory and prints the HTML and aggregate JSON paths.
The optional `--open` flag uses the machine's default browser; an available browser
tool may instead open the local HTML. Do not visit the fictional Instagram source
URLs. Never save the demo over an earlier user's report.

Explain these observable facts from the generated model:

- Three source posts: two Coffee (one Reel) and one Coding post.
- Two known IDs repeat within Coffee; one known ID is shared across the topics.
- The Coffee post's five observed likers do not cover its displayed total of eight.
- The Coffee Reel's commenter list was not collected. It is null, not zero.
- Topic totals describe all observations even when the post table is filtered.

Return the output path and one useful comparison plus one collection limit.
State clearly that all inputs are synthetic and that this demonstrates local
analysis/rendering, not live access or complete collection. The report's source
links remain fictional even if they look like ordinary Instagram URLs.

If local execution is unavailable, point to the prebuilt English or Turkish HTML
in [v0.2.0](https://github.com/GreedyC/instagram-list-inspector/releases/tag/v0.2.0)
and distinguish a downloaded example from a report generated in this session.
For live comparisons, return to the main skill's client/capture workflow after
the user supplies a real target. See [QUICKSTART.md](../QUICKSTART.md) for client
installation, invocation examples and troubleshooting.
