# Build notes

Competition: Fastest CSV Dedupe Sprint in Node (make.fun, $2, closes
2026-12-21T00:00:00Z). Judged text: `/output/entry.txt` must be UTF-8,
1–1000 characters; a house judge compares entries pairwise on
correctness first, then speed on large inputs, leanness, and clarity
(no ties). Exact rate ties break by playoff wins, then smaller text,
then earlier receipt — so the entry is kept lean at 989 characters.

Spec read from the kit: header printed once unchanged; exact duplicate
data rows removed keeping first occurrence and original order; rows
compared as whole lines; a single trailing empty line ignored; every
output line ends with a newline. No key column, no quoting rules —
whole-line equality is the duplicate definition.

## Variants benchmarked (Node v24.22.1, best of 5–7, synthetic CSV)

Round 1 (rows / approx. unique rows):

| variant | 20k / 5k | 200k / 50k | 200k / 199k | 500k / 1k |
| --- | ---: | ---: | ---: | ---: |
| naive `includes` O(n²) | 1808.7 ms | — | — | — |
| split + Set has/add | 5.2 ms | 64.3 ms | 88.6 ms | 352.7 ms |
| split + Set size-trick | 4.9 ms | 72.7 ms | 103.8 ms | 290.8 ms |
| indexOf scan + size-trick | 4.1 ms | 44.7 ms | 88.8 ms | 277.4 ms |
| split + filter/Set | 4.8 ms | 93.7 ms | 91.0 ms | 271.8 ms |

Round 2 (refining the scan family; VM timings are noisy, so the shape
matters more than any single cell):

| variant | 200k / 50k | 200k / 199k | 500k / 1k | 1M / 250k |
| --- | ---: | ---: | ---: | ---: |
| split + has/add | 71.8 ms | 43.0 ms | 131.1 ms | 408.3 ms |
| scan + has/add | 88.5 ms | 39.2 ms | 123.0 ms | 346.7 ms |
| scan + size-trick | 54.8 ms | 51.6 ms | 134.7 ms | 199.7 ms |
| scan + string concat | 45.1 ms | 52.4 ms | 124.8 ms | 216.2 ms |

Chosen: indexOf scan + size-trick + array join. It avoids the split
array (one pass, less memory), does one hash lookup per row, and was
fastest or near-fastest in the large cases that the judge's speed
criterion cares about — roughly 440× the naive baseline at 20k rows,
and about 2× split+has/add at 1M rows in round 2. String concat was
sometimes faster but reads worse and risks quadratic behaviour on
engines without rope optimisation, so clarity won that trade.

## Validation

- All variants cross-checked byte-identical on edge cases in both
  benchmark rounds (duplicates, no trailing newline, header only,
  blank rows, header-equal data row, quoted commas, CRLF).
- The shipped entry program itself: 10/10 cases byte-identical to
  expected output, run both with an argv id and with auto-discovery
  of the `.in` file; `node --check` passes.
- `main.py` (run as `python3 -P -s main.py`, the grader's flags)
  writes `/output/entry.txt` byte-identical to `main.mjs`:
  989 characters / 991 bytes, inside the 1–1000 character gate.
- No environment secrets needed; Node stdlib only.
