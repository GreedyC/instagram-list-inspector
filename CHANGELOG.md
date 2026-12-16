# Changelog

## Unreleased

- Reject symlinked parent directories in the release manifest before creating a
  ZIP, preventing listed files from being read through a substituted directory.
- Document untrusted browser content, the read-only collection boundary, export
  privacy limits and vulnerability reporting.
- Pin CI actions to verified commit SHAs and disable checkout credential persistence.

## 0.2.0 — 2026-12-12

- Classify source URLs as posts or Reels in the analysis and report (contributed
  in [#4](https://github.com/GreedyC/instagram-list-inspector/pull/4)).
- Add an offline synthetic demo, including prebuilt English/Turkish HTML reports
  and a Python runner that works from an installed skill folder.
- Add a first-report walkthrough, current Codex/Claude Code installation paths,
  client-specific invocation examples and troubleshooting.
- Make the Codex starter prompt open the offline-demo workflow; complete live
  requests continue through the existing collection workflow.
- Add an installable skill ZIP with an explicit public-file manifest and
  cross-platform packaging/demo smoke checks.

No live collection was added. The normalized input and export model remain
schema version 1; existing reports and privacy defaults are retained. A published
release and passing synthetic tests do not establish live Instagram access.

## 0.1.0 — 2026-10-28

Initial creator comparisons and offline HTML reports, with topic comparisons,
commenter/liker overlap, coverage evidence, aggregate and opt-in identity modes.
