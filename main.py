import os
import sys

# The judged entry is the Node program below (kept under 1000 characters):
# one pass over whole lines, a Set for exact-duplicate detection, the header
# kept once and first occurrences kept in original order.
ENTRY = """// Fast CSV dedupe: header once unchanged, exact duplicate data
// rows dropped, first occurrence and original order kept, a
// single trailing empty line ignored, newline after every row.
// One pass, one Set, one join; rows compared as whole lines, so
// quoted commas and CRLF endings pass through untouched.
import { readdirSync, readFileSync, writeFileSync } from "fs";

const name = readdirSync("/input")[0];
const lines = readFileSync("/input/" + name, "utf8").split("\\n");
if (lines[lines.length - 1] === "") lines.pop(); // trailing empty line

const seen = new Set();
const out = lines.length ? [lines[0]] : []; // header, unchanged
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  const before = seen.size;
  seen.add(row); // one lookup: size grows only for a new row
  if (seen.size > before) out.push(row);
}

const stem = name.endsWith(".in") ? name.slice(0, -3) : name;
writeFileSync("/output/" + stem + ".out",
  out.length ? out.join("\\n") + "\\n" : "");
"""


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w") as f:
            f.write(ENTRY)
    else:
        sys.stdout.write(ENTRY)


main()
