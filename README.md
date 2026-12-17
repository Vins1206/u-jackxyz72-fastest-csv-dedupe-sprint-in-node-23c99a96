# Fastest CSV Dedupe Sprint in Node — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Vins1206/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Vins1206/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
"Fastest CSV Dedupe Sprint in Node".

`main.py` writes the judged entry text to `/output/entry.txt`: a short Node
program `main.mjs` that reads `/input/<id>.in` and writes the deduplicated CSV
to `/output/<id>.out` — header printed once unchanged, exact duplicate data
rows removed keeping the first occurrence in original order, rows compared as
whole lines, a single trailing empty line ignored, every output line ending
in a newline. It scans line offsets with `indexOf` (never splits the file)
and decides each row with a single `Set` lookup.

## Run

```sh
python3 main.py        # writes /output/entry.txt
node main.mjs <id>     # the entry program itself
```
