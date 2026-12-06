# Contributing

Keep contributions generic. Never submit your personalized vault, private notes, credentials, employer records, or real document identifiers. Use synthetic fixtures in tests.

Use Python 3.10+ and the standard library. Run:

```sh
python3 -m unittest discover -s tests -v
python3 tools/release.py build
python3 tools/release.py check --artifact
```

Change canonical procedures in `.agents/skills/`, not duplicate rulebooks in optional adapters. Review root `AGENTS.md` as the **template's user-facing rules**, not as evidence about the maintainer's personal context. Keep all installs, connectors, schedules, and external writes explicitly opt-in.

Document behavior changes in `CHANGELOG.md`. Released seed files are immutable: bump the release version in `tools/release.py` and the optional plugin manifest for a subsequent release, then rebuild the release artifacts. Include tests for upgrade preservation, failure paths, and security boundaries. See `MAINTAINERS.md` for release preparation. Do not publish a release or push changes without maintainer approval.
