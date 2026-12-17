import os

ENTRY = '''// main.mjs <id>: /input/<id>.in -> /output/<id>.out, deduped.
import { readFileSync, writeFileSync } from "node:fs";
const id = process.argv[2];
const text = readFileSync(`/input/${id}.in`, "utf8");
const seen = new Set(), out = []; // emitted lines; kept, in order
let start = 0, header = true;
while (start < text.length) {
  let end = text.indexOf("\\n", start); // scan offsets, never split
  if (end < 0) end = text.length;      // last line may lack "\\n"
  const row = text.slice(start, end);  // whole line, compared as-is
  start = end + 1;
  if (header) { header = false; seen.add(row); out.push(row); continue; }
  const size = seen.size;
  seen.add(row);                       // single hash lookup:
  if (seen.size > size) out.push(row); // grew => first occurrence
}
// "" after a trailing "\\n" is never scanned: one trailing empty
// line ignored, blank rows inside dedupe like any row.
writeFileSync(`/output/${id}.out`, out.join("\\n") + (out.length ? "\\n" : ""));
'''

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
