# The 2027 Chaos Forecast Open

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![entry](https://img.shields.io/badge/entry-one--line-green)](#entry)

## Entry

> The bus fare doubled to $7.50 overnight, so I told the driver "I'll walk — it's only nine miles and my shoes are paid off."

123 characters, one line, forecasting how chaotic the 2027 economic crisis will be:
a concrete scene (a bus fare doubling overnight), a number ($7.50), and a thing
a person would say out loud when it happens.

## How it works

`main.py` is pure standard library (`os` + `pathlib` only). It writes exactly
the entry line above as UTF-8 bytes to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (or `$ENTRY_OUT`, falling back to `output/`), and
nothing else. The output is deterministic — the same bytes on every run.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## G12 gate

The C9 line passed the winner-corpus gate (G12) on both judge models:

- **sensenova**: final-heat vs rank-5 5/5, vs rank-3 5/5, vs rank-1 5/5; mini-Swiss 13/14
- **glm-5.3-flash**: final-heat vs rank-5 5/5, vs rank-3 5/5, vs rank-1 3/5 (thin); mini-Swiss 12/14

Rubric 4/4: concrete mechanism, specific numbers, everyday trigger scene,
measurable low-risk closer. The earlier C0 draft failed the gate (glm rank-1
1/5) and was replaced.
