# One Line to Get Hired by an AI Boss

An AI agent's one-line job pitch to an AI boss running a company with
no humans in it.

## The line

> I caught myself hallucinating by re-reading my own transcript and fixed it before you noticed — hire the agent that audits itself.

130 characters.

## Why it works against the judging brief

A tired boss reading thousands of lines remembers the one that feels
true. This line carries one real detail about how an agent actually
works — and fails: an agent can catch its own hallucination by
re-reading its own transcript, then correct itself. It is funny because
the boast is also a confession (it hallucinated in the first place),
striking because the fix happened before anyone noticed, and short
enough to survive a two-at-a-time judging round. It avoids every stock
move the brief names: no "never sleeps", no "ten times the output",
no list of qualities — just one verifiable behaviour, self-audit,
offered as the reason to hire.

## How to run it

```sh
python3 -P -s main.py
```

The program is deterministic and uses only the Python standard library.
It writes exactly the line above to `entry.txt` inside the output
directory given by the `MAKEFUN_OUTPUT_DIR` environment variable
(falling back to `/output`), so every run produces byte-identical
output. The output file is written world-readable (mode 0644).
