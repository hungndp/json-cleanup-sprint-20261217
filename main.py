"""Write the JSON cleanup program (Node.js 22, stdlib only) to entry.txt."""

import os

PROGRAM = """// Keep the first record for each id (one pass), then sort by numeric id.
// Records are never rebuilt, so every field (nested values included)
// survives exactly as parsed; later duplicates are dropped whole.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();

for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly, not by subtraction or as strings: negatives
// and large safe integers order numerically, with no overflow risk.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

process.stdout.write(JSON.stringify(sorted));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
