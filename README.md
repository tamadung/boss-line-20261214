# boss-line-20261214

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)

Entry for the [make.fun](https://make.fun) bounty
"One Line to Your Boss You'd Never Send"
(`u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70`).

The program writes exactly this one line (with no trailing newline) to `/output/entry.txt`:

> You called us 'a family here' while denying my leave for my actual family's funeral - so which family should I send the flowers to?

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` validates that the line is a single non-blank line of at most
200 characters and that the bytes written to `/output/entry.txt`
round-trip exactly.
