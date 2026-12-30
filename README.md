# iz

[![CI](https://github.com/xRookieFight/iz/actions/workflows/ci.yml/badge.svg)](https://github.com/xRookieFight/iz/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/xRookieFight/iz)](https://github.com/xRookieFight/iz/releases/latest)

A small log inspector for the [iyi](https://github.com/iyilang/iyi) programming language. A CLI and a library, with no third-party dependencies.

```text
iz server.log --stats
iz server.log --level error
cat server.log | iz --stats
```

```text
iz | 9 lines
------------------------
UNKNOWN: 1
TRACE: 0
DEBUG: 0
INFO: 3
WARN: 1
ERROR: 2
FATAL: 2
Repeated errors
2x [FATAL] Shutdown
2x [ERROR] Connection timed out
```

## Install

Download the archive for your platform from [Releases](https://github.com/xRookieFight/iz/releases), extract it, and run the binary. Verify the accompanying SHA-256 checksum before use.

## Build

Requires iyi 0.22.0 or later.

```sh
iyi build --release -o iz main.iyi
./iz examples/server.log --stats
iyi test
python3 tests/cli.py ./iz
```

Logs are read line by line from a file or stdin. Recognizes standard level prefixes, timestamped logs, and Minecraft's `[Server thread/INFO]` format. Unrecognized lines (including stack trace continuations) are counted as UNKNOWN rather than guessed. `--level` matches one exact severity; aliases such as WARNING, SEVERE and CRITICAL are accepted. Color is automatic on terminals, with `--color` and `--no-color` overrides.

## Library

Use the `iz.iyi` module directly in an iyi project. For another package, add the local dependency to your `iyi.mod`:

```text
require github.com/xrookiefight/iz v0.1.0
replace github.com/xrookiefight/iz => ../iz
```

```iyi
module main

import github.com/xrookiefight/iz::{Analyzer, Level, parse}

entry = parse("[12:01:00] [Server thread/WARN]: Slow tick")
puts entry.message # Slow tick

log = Analyzer.new
log.add("[ERROR] Connection timed out")
log.add("[ERROR] Connection timed out")
puts log.count(Level::Error) # 2

log.groups.each do |group|
  puts "#{group.count}x #{group.message}"
end
```

- `parse(line)` returns a typed `Entry` (level, message, original line).
- `parse_level(value)` converts level names and aliases to `Level`.
- `Analyzer.add(line)` parses and counts a line.
- `Analyzer.count(level)` and `Analyzer.total` report counts.
- `Analyzer.groups` returns ERROR/FATAL groups ordered by frequency, severity, then message.

Grouping uses the exact message after the prefix, not fuzzy matching. Memory use is proportional to the number of distinct error messages; no full file is retained. The library performs no terminal or file I/O. It does not infer levels for multiline continuations or parse JSON logs in this version.

To install the published library instead of a local checkout, use `iyi get github.com/xrookiefight/iz` and omit the `replace` directive.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and testing guidelines.
