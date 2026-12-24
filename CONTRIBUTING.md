# Profile maintenance

Preview README.md in a Markdown editor with HTML enabled. Open the SVGs directly to check the animated paths. Static renderers show the same routes without motion.

Run `python3 scripts/activity.py` from the repository root with Python 3.9+ and internet access. No packages or API keys are required. The script reads GitHub’s public contributions HTML once. Each column represents a day, with Sunday at the back and weeks progressing to the right. Height encodes GitHub’s relative level, not a commit count. The date range includes the current partial week. Missing days, stale responses or network errors fail the run before replacing the previous image.

The workflow runs daily at 04:17 UTC and on manual dispatch. On main it publishes changed dashboard files using the built-in token if branch rules allow. Set the Actions variable `PUBLISH_ACTIVITY` to `false` for artifact-only mode.

Keep project descriptions curated. Check the linked source before changing claims or removing an in-progress label.

The dashboard also queries the public GitHub REST API for owned repositories and authored PRs. Stars exclude forks. The 365-day streak window ends on the latest calendar date, including today even if it has no contributions. Trophies come from visible achievement labels on the public profile. If unavailable, the previous trophies remain in place.
