#!/bin/sh
set -eu
bin="${1:-./iz}"
out=$("$bin" examples/server.log --stats --no-color)
printf '%s\n' "$out" | grep -Fx 'iz | 9 lines'
printf '%s\n' "$out" | grep -Fx 'INFO: 3'
printf '%s\n' "$out" | grep -Fx '2x [ERROR] Connection timed out'
[ "$("$bin" examples/server.log --level error | wc -l)" -eq 2 ]
printf 'error: x\r\nINFO y\n' | "$bin" --level error | grep -Fx 'error: x'
"$bin" --help | grep -F 'Usage: iz'
if "$bin" --level nope >/dev/null 2>&1; then exit 1; fi
if "$bin" --level >/dev/null 2>&1; then exit 1; fi
if "$bin" --bogus >/dev/null 2>&1; then exit 1; fi
if "$bin" /nonexistent/iz-log >/dev/null 2>&1; then exit 1; fi
[ -z "$(printf '' | "$bin")" ]
echo 'CLI smoke checks passed'
