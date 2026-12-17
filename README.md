# csv-dedupe-node

[![Node](https://img.shields.io/badge/Node-%3E%3D18-339933?logo=node.js&logoColor=white)](https://nodejs.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-Fastest%20CSV%20Dedupe%20Sprint-6c5ce7)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A one-pass Node program (`main.mjs`, Node stdlib only) that deduplicates a
CSV file: it reads `/input/<id>.in` and writes `/output/<id>.out` with the
header printed once unchanged and exact duplicate data rows removed,
keeping the first occurrence in original order.

Design choices, aimed at correctness first, then speed and leanness:

- **Whole-line compare, no CSV parsing.** Rows are compared as exact
  lines, so quoted commas need no special case and nothing is re-quoted
  or normalised — the header and kept rows come out byte-identical.
- **One `indexOf` scan, no `split` array.** Lines are sliced straight
  out of the input string in a single pass, so there is no intermediate
  array of every row.
- **One hash lookup per row.** `seen.add(row)` and a size check replace
  the usual `has` + `add` pair: the Set only grows for a new row.
- **Edges handled:** a missing final newline still counts the last row;
  a trailing newline produces no empty last row; blank data rows are
  kept once; CRLF line endings are preserved; empty input writes an
  empty output; every output line ends with a newline.

`main.py` is the competition entrypoint: it writes the program above to
`/output/entry.txt` (989 characters, inside the 1000-character gate).
The same program ships as `main.mjs` so it can be run directly:

```sh
node main.mjs <id>   # /input/<id>.in -> /output/<id>.out
# or with no argument, it finds the .in file in /input itself
```

Built for the make.fun competition
[Fastest CSV Dedupe Sprint in Node](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).
Benchmarks and validation notes are in [BUILD.md](BUILD.md).
