import os

ENTRY = r'''// main.mjs — one-pass CSV dedupe, whole lines, first wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const id = process.argv[2] ?? readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const text = readFileSync(`/input/${id}.in`, 'utf8');
const seen = new Set(), out = [];
let start = 0, first = true;
// indexOf scan: no split array, no CSV parsing; whole-line
// compare, so quoted commas need no special case.
while (start < text.length) {
  let end = text.indexOf('\n', start);
  if (end < 0) end = text.length; // last row may lack a newline
  const row = text.slice(start, end);
  if (first) { out.push(row); first = false; } // header once, unchanged
  else { // one hash lookup: Set size grows only for a new row
    const n = seen.size; seen.add(row);
    if (seen.size > n) out.push(row);
  }
  start = end + 1; // trailing newline ends loop: no empty last row
}
writeFileSync(`/output/${id}.out`, out.length ? out.join('\n') + '\n' : '');
'''

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(ENTRY)


if __name__ == '__main__':
    main()
