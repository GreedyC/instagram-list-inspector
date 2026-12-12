# Contributing

Small fixes, reproducible reports and first-use feedback are welcome. Describe
the job you were trying to complete and the behavior you expected. Search existing
issues and PRs before starting overlapping work.

For a bug report, include the released version or commit, OS, Python version and
Codex/Claude surface. State whether it happens in the offline demo or in live UI
observation. Use synthetic or redacted examples. Never attach participant lists,
raw responses, private screenshots, passwords, cookies or tokens.

For code changes:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/demo.py
```

On Windows use `py -3`. Runtime/demo helpers use Python 3.10+ and the standard
library. Preserve the distinction between absent data and an empty observed list,
stable IDs and provisional handles, and partial and complete evidence. Add a
regression for behavior changes; docs-only changes do not need wording tests.

Documentation and skill improvements should preserve the user's requested task
and the actual tool permissions. A demo request must not start live collection.
AI assistance is welcome when disclosed; test and review its output as any other
contribution. Do not claim independent human review unless it occurred.

The release ZIP uses `scripts/build_release.py` and an explicit manifest so tests,
working reports, snapshots and local files are not bundled. Add required public
resources to that manifest when the installed skill needs them.
