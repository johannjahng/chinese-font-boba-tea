# Agent Instructions

Read [`docs/development.md`](docs/development.md) before you change anything.
It describes the tooling, how to build and test, and the conventions for code,
commits, branches, and pull requests.

## Project Overview

珍奶圓體 (Boba Tea) is a free Chinese font: jf open 粉圓, a rounded Traditional
Chinese font made for Taiwan, with the characters it lacks (Simplified Chinese,
rare Traditional Chinese and Korean) filled in from 資源圓體 (Resource Han
Rounded). It is for anyone who wants 粉圓's look in all of Chinese, Japanese,
Korean and English, and is released as a TrueType font on GitHub.

## File Structure

- `tools/build.py`: downloads the source fonts from their official releases,
  checks their SHA-256, and builds `build/BobaTea-Regular.ttf` with the
  licenses beside it. `tools/specimen.py`: draws `docs/specimen.png`, the
  sample the README shows, with the built font.
- `OFL.txt`: the license, with every copyright holder of the source fonts.
  `Kosugi-Maru-Apache-2.0.txt`: the license of the Kosugi Maru parts of 粉圓.
- `tests/`: the tests. `.github/workflows/`: the checks.
- `pyproject.toml`: the dependencies, and the font's version.
- Not committed: `.cache/`, where the downloads go, and `build/`.

### What Not to Touch

- Do not edit vendored code, such as Git submodules and third-party
  directories. Change it upstream and update the pinned version instead.

- Keep the license text of `OFL.txt` and `Kosugi-Maru-Apache-2.0.txt` word for
  word. Only the copyright lines at the top of `OFL.txt` change, when the source
  fonts change. Keep each on one line that starts with `Copyright (c)`, and
  give no other file at the top a name with "license" or "copying" in it:
  otherwise GitHub can't tell the repository's license.

## Design Rules

The agreed design rules live in `docs/design-rules.md`. Follow them, and do not
change them without asking.

## Documentation

`README.md` is the entry point. Keep it brief so that readers see at a glance
what the project is for. Besides a short description, include only what helps
with that: the project's logo, badges such as the build status, and a
screenshot if the program has a graphical interface.

Put everything else in documents under `docs/`:

- `docs/development.md`: the development environment, how to build and test,
  and the conventions to follow.
- `docs/sources.md`: what the font takes from each source font, and how.
- `docs/design-rules.md`: the agreed design rules.
- Any other subject gets a document of its own, such as `docs/wiring.md` or
  `docs/configuration.md`.

`README.md` is also the index of these documents. It holds a table with one row
per document, which links to the document and says in one line what it covers.
Update the table whenever a document is added, renamed, or removed.

End every document under `docs/` with a link back to the README:

```markdown
[Back to the README](../README.md)
```

Write what users read, the README and the release notes, in Traditional
Chinese first, then Simplified Chinese where it helps, then English. The
documents under `docs/` are in English.
