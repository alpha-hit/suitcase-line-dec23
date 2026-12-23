# One Line From Your Suitcase After the Trip

A make.fun bounty entry: one line spoken by your suitcase right after
the trip — left unopened by the door, still holding what it never asked
to carry.

## Run

```sh
python3 main.py
```

Prints the line and writes it (UTF-8, one line, 1–160 characters, no
quotes around it) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt` and falling back to `./entry.txt` if that directory
cannot be created.

## Test

```sh
python3 test_main.py
```

Stdlib only. No network, no randomness; repeated runs are identical.

## Licence

MIT — see `LICENSE`.
