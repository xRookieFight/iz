# Contributing to iz

Thanks for helping improve iz. Keep it small, predictable, and easy to use both from the terminal and from an iyi program.

## Development

Install [iyi 0.22.0](https://github.com/iyilang/iyi/releases/tag/v0.22.0), then:

```sh
iyi build -o iz main.iyi
iyi test
python3 tests/cli.py ./iz
```

On Windows use `iyi build -o iz.exe main.iyi` and `python tests/cli.py .\iz.exe`.

## What to change

- Keep log parsing and aggregation in `iz.iyi`; put terminal and argument handling in `main.iyi`.
- Preserve original lines and use exact levels. Do not guess a severity from arbitrary text.
- Avoid third-party dependencies. Prefer straightforward APIs and meaningful names.
- Add a regression test for new formats and bug fixes. Use small synthetic log fixtures; never commit real server logs, tokens, or personal information.

Open an issue for substantial API or format changes before implementing them. A pull request should explain the motivation, scope, and how you tested it. Keep unrelated edits out and use English commit messages.

## Releases

Maintainers publish a versioned GitHub release after CI is green. The release workflow builds and tests binaries from its tag, then attaches archives and checksums to the release.
